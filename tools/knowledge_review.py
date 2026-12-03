#!/usr/bin/env python3
"""Derive review state from exact Markdown blobs and append-only AI evidence."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urlsplit

LEDGER = "reviews/ledger.jsonl"
REVIEW = "_review.md"
PUBLIC_DIRS = ("incidents", "analysis", "methodology", "internal")
COMPLETE = {"supported", "revised"}
INCOMPLETE = {"partial", "needs_revision", "inaccessible"}
SHA = re.compile(r"[0-9a-f]{40}")
POLICY = "reviews/policy.json"
LABELS = {
    "current": "AI再検証済み・現行知見",
    "historical": "AI再検証済み・時点記録",
    "navigation": "AI再検証済み・索引・運用基準",
    "expired": "再検証期限超過",
    "changed": "本文・依存資料変更",
    "partial": "部分確認",
    "needs_revision": "要修正",
    "inaccessible": "根拠取得不能",
    "unreviewed": "未検証",
}
SCOPES = {"current_knowledge": "現行知見", "historical_record": "時点記録", "navigation": "索引・運用基準"}


def public_paths(root: Path) -> set[str]:
    paths = {p.relative_to(root).as_posix() for p in root.glob("*.md") if p.is_file()}
    for name in PUBLIC_DIRS:
        paths.update(p.relative_to(root).as_posix() for p in (root / name).rglob("*.md") if p.is_file())
    return {p for p in paths if not any(part.startswith(".") for part in p.split("/"))
            and (root / p).resolve().is_relative_to(root.resolve())}


def scope_for(path: str) -> str:
    if path.startswith("internal/audit/"):
        return "historical_record"
    if (Path(path).name in {"index.md", "log.md"} or path in {"README.md", "AGENTS.md", "methodology/knowledge-review-standard.md"}
            or path.startswith("internal/design/")):
        return "navigation"
    return "current_knowledge"


def load_policy(root: Path) -> dict:
    policy = json.loads((root / POLICY).read_text(encoding="utf-8"))
    classes = policy["classes"]
    if policy["schemaVersion"] != 1 or not classes:
        raise ValueError("invalid review policy schema")
    for key, rule in classes.items():
        if type(rule["days"]) is not int or rule["days"] < 1 or not rule["label"].strip():
            raise ValueError(f"invalid review class: {key}")
    references = list(policy["defaults"].values()) + list(policy["incidentPriority"].values())
    references += [r["class"] for r in policy["overrides"].values()]
    if set(references) - classes.keys():
        raise ValueError("undefined review class")
    if any(not path_valid(p) or not r["reason"].strip() for p, r in policy["overrides"].items()):
        raise ValueError("invalid review override")
    return policy


def review_class(path: str, scope: str, inc_priority: str | None, policy: dict) -> tuple[str, str]:
    # Overrides may shorten a cadence, never make a live incident less urgent.
    if inc_priority is not None:
        key = policy["incidentPriority"][inc_priority]
        reason = f"事案の監視優先度 {inc_priority}"
    else:
        key = policy["defaults"].get(path.split("/")[0], policy["defaults"][scope]) if scope == "current_knowledge" else policy["defaults"][scope]
        reason = SCOPES[scope]
    override = policy["overrides"].get(path)
    if override and scope == "current_knowledge":
        if inc_priority is None or policy["classes"][override["class"]]["days"] <= policy["classes"][key]["days"]:
            key, reason = override["class"], override["reason"]
    return key, reason


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def timestamp(value: str) -> datetime:
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("review timestamp must include offset")
    return d


def path_valid(p: str) -> bool:
    return isinstance(p, str) and p.endswith(".md") and not p.startswith("/") and "\\" not in p and all(x not in {"", ".", ".."} for x in p.split("/"))


def sha_valid(s: str) -> bool:
    return isinstance(s, str) and bool(SHA.fullmatch(s))


def load(root: Path, now: datetime) -> dict[str, list[dict]]:
    history: dict[str, list[dict]] = {}
    for line_no, line in enumerate((root / LEDGER).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
            p, result = e["path"], e["result"]
            at = timestamp(e["attempted_at"])
            if not path_valid(p) or not sha_valid(e["blob_sha"]) or result not in COMPLETE | INCOMPLETE:
                raise ValueError("invalid path, blob or result")
            if at > now or e["scope"] != scope_for(p):
                raise ValueError("future timestamp or wrong scope")
            if not e["reviewer"].startswith("AI:") or not e["reviewer"][3:].strip():
                raise ValueError("reviewer must identify AI")
            if not all(isinstance(e[k], str) and e[k].strip() for k in ("findings", "limits")):
                raise ValueError("review lacks findings or limits")
            deps = e["dependencies"]
            if not isinstance(deps, dict) or any(not path_valid(k) or k == p or not sha_valid(v) for k, v in deps.items()):
                raise ValueError("invalid dependency blobs")
            evidence = e["evidence"]
            if not isinstance(evidence, list):
                raise ValueError("invalid evidence")
            external = False
            for item in evidence:
                u = urlsplit(item["url"])
                if u.scheme not in {"http", "https"} or not u.netloc or not item["finding"].strip():
                    raise ValueError("invalid evidence entry")
                own_repo = (u.netloc.lower() == "github.com" and u.path.lower().startswith("/4i7/denno-watch")) or (u.netloc.lower() == "raw.githubusercontent.com" and u.path.lower().startswith("/4i7/denno-watch/")) or u.netloc.lower() == "4i7.github.io"
                external |= not own_repo
            if result in COMPLETE:
                if e["scope"] == "current_knowledge":
                    if not external:
                        raise ValueError("current knowledge requires external evidence")
                    if not isinstance(e.get("countercheck"), str) or not e["countercheck"].strip():
                        raise ValueError("current knowledge requires an explicit counterevidence/limits check")
                if not evidence and not deps:
                    raise ValueError("completed review requires evidence or dependency")
            items = history.setdefault(p, [])
            if items and at <= timestamp(items[-1]["attempted_at"]):
                raise ValueError("duplicate or out-of-order review attempt")
            items.append(e)
        except (KeyError, TypeError, AttributeError, ValueError) as exc:
            raise ValueError(f"{LEDGER}:{line_no}: {exc}") from exc
    return history


def derive(root: Path, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    paths = public_paths(root)
    blobs = {p: blob_sha((root / p).read_bytes()) for p in paths}
    history = load(root, now)
    policy = load_policy(root)
    # Local import avoids a cycle with the catalog's front-matter parser.
    from build_monitoring import POLICY as MONITOR_POLICY, priority_mapping, incident_priority, parse_front_matter
    monitor_policy = json.loads((root / MONITOR_POLICY).read_text(encoding="utf-8"))
    mapping = priority_mapping(monitor_policy)
    rows = []
    for p in sorted(paths):
        items = history.get(p, [])
        last = items[-1] if items else None
        successful = [e for e in items if e["result"] in COMPLETE]
        last_complete = successful[-1] if successful else None
        scope = scope_for(p)
        priority = None
        if p.startswith("incidents/") and scope == "current_knowledge":
            meta, _ = parse_front_matter((root / p).read_text(encoding="utf-8-sig"))
            priority, _ = incident_priority(p, meta.get("incident") or {}, monitor_policy, mapping)
        klass, reason = review_class(p, scope, priority, policy)
        interval = policy["classes"][klass]["days"]
        expires = timestamp(last_complete["attempted_at"]) + timedelta(days=interval) if last_complete else None
        changed = bool(last and (last["blob_sha"] != blobs[p] or any(blobs.get(k) != v for k, v in last["dependencies"].items())))
        if not last:
            state = "unreviewed"
        elif changed:
            state = "changed"
        elif last["result"] in INCOMPLETE:
            state = last["result"]
        elif expires is not None and now >= expires:
            state = "expired"
        else:
            state = {"current_knowledge": "current", "historical_record": "historical", "navigation": "navigation"}[scope]
        rows.append({"path": p, "blobSha": blobs[p], "scope": scope, "state": state,
                     "label": LABELS[state], "reviewClass": klass, "intervalDays": interval,
                     "reviewReason": reason, "classLabel": policy["classes"][klass]["label"],
                     "lastAttempt": last, "lastCompleteAt": last_complete["attempted_at"] if last_complete else None,
                     "expiresAt": expires.isoformat() if expires else None})
    return {"schemaVersion": 1, "asOf": now.isoformat(), "policy": policy,
            "total": len(rows), "counts": dict(Counter(r["state"] for r in rows)), "documents": rows}


def markdown(data: dict) -> str:
    def cell(v):
        return str(v or "—").replace("|", "／").replace("\n", " ").replace("[", "［").replace("]", "］").replace("<", "＜").replace(">", "＞").replace("\\", "／")
    lines = ["# 全資料の知見再検証台帳", "",
             f"生成時点: {data['asOf']}。対象: {data['total']}文書。再検証周期は知見の変動性・事案の状態・影響に応じて設定し、新証拠や本文変更時は前倒しする。",
             "この表は生成時点の状態。本文・重要依存資料の版とレビュー証跡を照合する。AIによる評価であり、独立検証や絶対的な正確性を保証しない。時点記録・索引の検証を現行知見の検証と混同しない。未検証は誤りの認定ではない。",
             "", "[判定基準とレビュー方法](methodology/knowledge-review-standard.md)", "",
             " / ".join(f"{LABELS[k]} {v}件" for k, v in sorted(data["counts"].items())), "",
             "| 資料 | 範囲・周期 | 状態（生成時点） | 最終完全レビュー | 次回期限 | 最新試行・確認結果 |",
             "| --- | --- | --- | --- | --- | --- |"]
    for r in data["documents"]:
        last = r["lastAttempt"]
        detail = f"{cell(last['attempted_at'])} / {cell(last['result'])} / {cell(last['findings'])} / 限界: {cell(last['limits'])}" if last else "証跡なし"
        lines.append(f"| [{cell(r['path'])}]({quote(r['path'], safe='/')}) | {SCOPES[r['scope']]}・{r['intervalDays']}日（{cell(r['reviewReason'])}） | {r['label']} | {cell(r['lastCompleteAt'])} | {cell(r['expiresAt'])} | {detail} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = derive(Path(__file__).resolve().parents[1])
    if args.output:
        args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"total": data["total"], "counts": data["counts"]}, ensure_ascii=False))
