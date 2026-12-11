#!/usr/bin/env python3
"""Derive monitoring state for every incident from canonical Markdown and append-only evidence events."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urlsplit

from build_site_catalog import ROOT, parse_front_matter
from okf import visible_path

JST = timezone(timedelta(hours=9))
MONITOR = "_monitoring.md"
POLICY = "internal/monitoring/policy.json"
EVENTS = "internal/monitoring/events.jsonl"
COMPLETE = {"new_record", "material_update", "no_material_change"}
INCOMPLETE = {"partial", "primary_unavailable", "candidate_pending"}
RESULT_LABELS = {
    "new_record": "新規収録", "material_update": "実質更新反映済み",
    "no_material_change": "一次再確認・実質差分なし",
    "partial": "部分確認", "primary_unavailable": "一次資料取得不能",
    "candidate_pending": "続報候補・未検証", "legacy_check": "従来の確認日あり・結果内訳なし",
    "no_recorded_check": "確認日記録なし",
}
ACTION_LABELS = {"retry_evidence": "一次資料を再取得", "review": "一次資料を再確認",
                 "triage": "優先度を分類", "scheduled": "次回期限を待つ"}
FRESHNESS_LABELS = {"due": "確認期限到来", "not_due": "次回確認期限前",
                    "missing": "確認日未記録", "triage": "分類要確認"}


def timestamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp requires UTC offset: " + value)
    return parsed


def check_date(value: str | None) -> date | None:
    if not value:
        return None
    return timestamp(value).astimezone(JST).date()


def load_events(root: Path, paths: set[str]) -> dict[str, list[dict]]:
    events: dict[str, list[dict]] = {}
    seen = set()
    last_confirmed = {}
    for line in (root / EVENTS).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        event = json.loads(line)
        path = event["path"]
        result = event["result"]
        recorded = timestamp(event["recorded_at"])
        if path not in paths or result not in COMPLETE | INCOMPLETE:
            raise ValueError(f"invalid monitoring event: {path}, {result}")
        if not event.get("detail") or not event.get("audit", "").startswith("internal/audit/") or not (root / event["audit"]).is_file():
            raise ValueError(f"event lacks audit evidence: {path}")
        sources = event.get("sources")
        if not isinstance(sources, list) or any(urlsplit(s).scheme not in {"https", "http"} or not urlsplit(s).netloc for s in sources):
            raise ValueError(f"invalid source URLs: {path}")
        if result in COMPLETE:
            if not sources or not event.get("checked_at") or timestamp(event["checked_at"]) > recorded:
                raise ValueError(f"completed event lacks valid primary check: {path}")
            confirmed = timestamp(event["checked_at"])
            if path in last_confirmed and confirmed < last_confirmed[path]:
                raise ValueError(f"confirmed check moves backwards: {path}")
            last_confirmed[path] = confirmed
        elif event.get("checked_at") is not None:
            raise ValueError(f"incomplete event cannot advance confirmed check: {path}")
        key = (path, event["recorded_at"], result)
        if key in seen:
            raise ValueError(f"duplicate event: {key}")
        seen.add(key)
        history = events.setdefault(path, [])
        if history and recorded < timestamp(history[-1]["recorded_at"]):
            raise ValueError(f"out-of-order event: {path}")
        history.append(event)
    return events


def priority_mapping(policy: dict) -> dict:
    mapping = {}
    for priority, statuses in policy["statuses"].items():
        for status in statuses:
            if status in mapping:
                raise ValueError(f"duplicate policy status: {status}")
            mapping[status] = priority
    return mapping


def incident_priority(path: str, inc: dict, policy: dict, mapping: dict) -> tuple[str, str]:
    override = policy["overrides"].get(path)
    if override and any(inc.get(k) != v for k, v in override.get("when", {}).items()):
        override = None
    priority = override["priority"] if override else mapping.get(inc.get("incident_status"), "TRIAGE")
    return priority, override["reason"] if override else policy["priorities"][priority]["label"]


def derive(root: Path, as_of: date) -> dict:
    paths = {p.relative_to(root).as_posix() for p in (root / "incidents").rglob("*.md")
             if p.name not in {"index.md", "log.md"} and len(p.relative_to(root).parts) == 3
             and visible_path(p.relative_to(root).as_posix()) and p.resolve().is_relative_to(root.resolve())}
    policy = json.loads((root / POLICY).read_text(encoding="utf-8"))
    mapping = priority_mapping(policy)
    if set(policy["overrides"]) - paths:
        raise ValueError("monitoring override refers to missing incident")
    events = load_events(root, paths)
    migration = policy["migration"]
    cutoff = timestamp(migration["cutoff"])
    legacy_paths = set(migration["legacy_paths"])
    rows = []
    for path in sorted(paths):
        meta, _ = parse_front_matter((root / path).read_text(encoding="utf-8-sig"))
        inc = meta.get("incident") or {}
        if not inc or not inc.get("incident_status"):
            raise ValueError(f"missing incident status: {path}")
        raw_status = inc["incident_status"]
        priority, reason = incident_priority(path, inc, policy, mapping)
        rule = policy["priorities"][priority]
        checked = inc.get("public_record_checked_at")
        checked_day = check_date(checked)
        history = events.get(path, [])
        last = history[-1] if history else None
        if last and check_date(last["recorded_at"]) > as_of:
            raise ValueError(f"monitoring event recorded after as-of date: {path}")
        complete = [e for e in history if e["result"] in COMPLETE]
        if complete and (not checked or timestamp(complete[-1]["checked_at"]) != timestamp(checked)):
            raise ValueError(f"latest completed event must equal canonical check timestamp: {path}")
        if not complete and checked and timestamp(checked) >= cutoff:
            raise ValueError(f"post-migration confirmed check missing completed event: {path}")
        if path not in legacy_paths and not complete:
            raise ValueError(f"new incident lacks completed monitoring event: {path}")
        if checked_day and checked_day > as_of:
            raise ValueError(f"future check date: {path}")
        result = last["result"] if last else ("legacy_check" if checked else "no_recorded_check")
        due = checked_day + timedelta(days=rule["days"]) if checked_day else None
        freshness = ("triage" if priority == "TRIAGE" else "missing" if due is None
                     else "due" if due <= as_of else "not_due")
        pending = result in INCOMPLETE
        # Follow-up candidates and blocked attempts override routine cadence.
        action = "retry_evidence" if pending else "triage" if priority == "TRIAGE" else "review" if freshness in {"missing", "due"} else "scheduled"
        rows.append({
            "path": path, "title": meta.get("title") or path, "scope": "international" if "/international/" in path else "domestic",
            "incident_status": raw_status, "latest_public_update": inc.get("latest_public_update"),
            "last_checked_at": checked, "latest_result": result,
            "last_event": last, "history": history,
            "priority": priority, "priority_reason": reason,
            "watch_for": rule["watch"], "next_check_on": due.isoformat() if due else None,
            "freshness": freshness, "action": action,
        })
    order = {"P0": 0, "P1": 1, "TRIAGE": 2, "P2": 3, "P3": 4}
    rows.sort(key=lambda r: (r["action"] == "scheduled", order[r["priority"]],
                             r["action"] != "retry_evidence", r["next_check_on"] or "", r["path"]))
    counts = {}
    for scope in ("domestic", "international"):
        subset = [r for r in rows if r["scope"] == scope]
        counts[scope] = {"total": len(subset)}
        for field in ("priority", "latest_result", "freshness", "action"):
            counts[scope][field] = dict(Counter(r[field] for r in subset))
    return {"schemaVersion": 1, "asOf": as_of.isoformat(), "counts": counts, "incidents": rows}


def markdown(data: dict) -> str:
    def cell(value):
        return str(value or "—").replace("|", "／").replace("\n", " ").replace("<", "＜").replace(">", "＞")
    lines = ["# 事案別・情報更新と再確認台帳", "",
             f"判定基準日（日本時間）: {data['asOf']}。Markdown正本と確認イベントから自動生成。基準日を過ぎた場合、期限の状態は現在時刻と一致しない場合があります。",
             "事故の収束、一次資料の確認結果、次回期限は独立です。期限前は未確認を意味せず、取得不能も新情報なしを意味しません。"]
    for scope, label in (("domestic", "国内"), ("international", "海外比較")):
        summary = data["counts"][scope]
        lines.extend(["", f"## {label}（{summary['total']}件）", "",
                      "確認結果: " + " / ".join(f"{RESULT_LABELS[k]} {v}件" for k,v in sorted(summary["latest_result"].items())),
                      "期限: " + " / ".join(f"{FRESHNESS_LABELS[k]} {v}件" for k,v in sorted(summary["freshness"].items())), ""])
        for priority in ("P0", "P1", "TRIAGE", "P2", "P3"):
            group = [r for r in data["incidents"] if r["scope"] == scope and r["priority"] == priority]
            if not group:
                continue
            lines.extend([f"### {priority}（{len(group)}件）", "",
                          "| 事案 | 公開状態 | 最終公表 | 最終確認 | 確認結果 | 期限状態・次回 | 次の作業 | 次に追う事項 |",
                          "| --- | --- | --- | --- | --- | --- | --- | --- |"])
            for r in group:
                title = cell(r["title"]).replace("[", "［").replace("]", "］").replace("\\", "／")
                result = RESULT_LABELS[r["latest_result"]]
                if r["last_event"]:
                    result += "・" + cell(r["last_event"]["recorded_at"]) + "・" + cell(r["last_event"]["detail"]) + f" [監査]({quote(r['last_event']['audit'], safe='/')})"
                lines.append(f"| [{title}]({quote(r['path'], safe='/')}) | {cell(r['incident_status'])} | {cell(r['latest_public_update'])} | {cell(r['last_checked_at'])} | {result} | {FRESHNESS_LABELS[r['freshness']]} / {cell(r['next_check_on'])} | {ACTION_LABELS[r['action']]} | {cell(r['priority_reason'])}：{cell(r['watch_for'])} |")
            lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--as-of", type=date.fromisoformat, default=datetime.now(JST).date())
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = derive(ROOT, args.as_of)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data["counts"], ensure_ascii=False))


if __name__ == "__main__":
    main()
