#!/usr/bin/env python3
"""Audit Denno-Watch's complete Markdown/OKF corpus, without network access.

Scope: every Markdown file, all domestic/international incident front matters,
all internal Markdown links, source IDs and footnote references, and yearly
index coverage. This is a structural and provenance audit; it does not assert
that externally published facts or remote source URLs have been reverified.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from okf import (VERSION, RESERVED, parse_front_matter, is_concept, items, absent,
                 timestamp, source_entries, local_target, inside, path_fields)

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")
NOTE_RE = re.compile(r"^\[\^([^\]]+)\]:", re.M)
NOTE_USE_RE = re.compile(r"\[\^([^\]]+)\]")
URL_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
REQUIRED_FIELDS = (
    "organization", "sector", "jurisdiction", "incident_status",
    "attack_type", "first_disclosed_at", "latest_public_update", "data_exposure"
)
CORE_DIRECTORIES = ("analysis", "methodology", "incidents")


def check() -> dict:
    docs = sorted(ROOT.rglob("*.md"))
    concept_count = 0
    errors: list[dict] = []
    warnings: list[dict] = []
    by_kind: Counter[str] = Counter()
    domestic: Counter[str] = Counter()
    qa: list[dict] = []

    def add(level: str, path: Path, code: str, detail: str) -> None:
        item = {"path": path.relative_to(ROOT).as_posix(), "code": code, "detail": detail}
        (errors if level == "error" else warnings).append(item)

    for path in docs:
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if not path.resolve().is_relative_to(ROOT.resolve()):
            add("error", path, "external_symlink", "outside bundle")
            continue
        text = path.read_text(encoding="utf-8")
        try:
            meta, parsed_body = parse_front_matter(text)
        except ValueError as exc:
            add("error", path, "invalid_yaml", str(exc))
            continue
        concept_count += is_concept(rel.as_posix(), meta)
        if rel.as_posix() == "index.md" and (meta.get("okf_version") != VERSION or not meta.get("title") or not meta.get("description")):
            add("error", path, "bundle_metadata", "expected quoted OKF version, title and description")
        if path.name in RESERVED and rel.as_posix() != "index.md" and text.startswith("---\n"):
            add("error", path, "reserved_frontmatter", "nested index/log must have no frontmatter")
        parts = rel.parts
        kind = parts[0] if parts else "root"
        by_kind[kind] += 1
        is_incident = (len(parts) == 3 and parts[0] == "incidents"
                       and parts[1] in {"2023", "2024", "2025", "2026", "international"}
                       and path.name not in RESERVED)
        if kind in CORE_DIRECTORIES and path.name not in RESERVED and not is_concept(rel.as_posix(), meta):
            add("error", path, "missing_concept_type", "Denno Watch knowledge records require a type")
        body = parsed_body
        if is_concept(rel.as_posix(), meta):
            for key in ("title", "status"):
                if key not in meta:
                    add("warning", path, "missing_top_key", key)
            for tag in items(meta.get("tags")):
                if not isinstance(tag, str):
                    add("error", path, "non_string_tag", repr(tag))
            if meta.get("status") not in (None, "", "draft", "stable", "deprecated"):
                add("warning", path, "unknown_status", str(meta.get("status")))
            generated = meta.get("generated")
            if not absent(generated):
                if not isinstance(generated, dict) or not isinstance(generated.get("by"), str) or not generated["by"].strip():
                    add("error", path, "invalid_generated", "generated.by required")
                elif not absent(generated.get("at")) and timestamp(generated["at"]) is None:
                    add("error", path, "invalid_timestamp", "generated.at")
            for event in items(meta.get("verified")):
                if not isinstance(event, dict) or not isinstance(event.get("by"), str) or not event["by"].strip() or timestamp(event.get("at")) is None:
                    add("error", path, "invalid_verification", repr(event))
            if not absent(meta.get("stale_after")) and timestamp(meta["stale_after"]) is None:
                add("error", path, "invalid_timestamp", "stale_after")
            sources = source_entries(meta)
            if len(sources) != len(items(meta.get("sources"))):
                add("error", path, "invalid_source", "sources entries require a non-empty resource")
            ids = [s["id"] for s in sources if isinstance(s.get("id"), str)]
            for sid, count in Counter(ids).items():
                if count > 1:
                    add("error", path, "duplicate_source_id", sid)
            for s in sources:
                if not absent(s.get("last_modified")) and timestamp(s["last_modified"]) is None:
                    add("error", path, "invalid_timestamp", "sources.last_modified")
            for window in [meta.get("usage_window")] + [s.get("usage_window") for s in sources]:
                if not absent(window) and (not isinstance(window, dict) or any(timestamp(window.get(k)) is None for k in ("from", "to"))):
                    add("error", path, "invalid_timestamp", "usage_window")
            for field, value in path_fields(meta):
                # Scope descriptors need not resolve; explicit paths must not escape.
                if urlsplit(value).scheme or value.startswith("//"):
                    continue
                if not (value.startswith(("/", "./", "../")) or value.endswith(".md")):
                    continue
                target = local_target(rel.as_posix(), value)
                if target is None or not inside(ROOT, target):
                    add("error", path, "escaping_path_field", f"{field}: {value}")
                elif not (ROOT / target).exists():
                    add("warning", path, "broken_path_field", f"{field}: {value}")
            if is_incident:
                domestic[parts[1]] += 1
                if meta.get("type") != "Cybersecurity Incident":
                    add("error", path, "incident_type", "wrong or missing type")
                fields = meta.get("incident")
                if not isinstance(fields, dict):
                    add("error", path, "missing_incident", "incident mapping absent")
                    fields = {}
                for field in REQUIRED_FIELDS:
                    if field not in fields:
                        add("warning", path, "missing_incident_field", field)
                if "public_record_checked_at" not in fields:
                    add("warning", path, "missing_checked_at", "last active source check not recorded")
                if not sources:
                    add("warning", path, "missing_sources", "sources front matter absent")
                if len(body.strip()) < 1100:
                    add("warning", path, "thin_body", f"only {len(body.strip())} characters")
                qa.append({
                    "path": rel.as_posix(), "date": fields.get("latest_public_update"),
                    "checked": fields.get("public_record_checked_at"),
                    "exposure": fields.get("data_exposure"), "source_count": len(sources),
                    "body_chars": len(body.strip()),
                })
        defs = NOTE_RE.findall(body)
        for fid, count in Counter(defs).items():
            if count > 1:
                add("error", path, "duplicate_footnote_definition", fid)
        note_uses = []
        for line in body.splitlines():
            if not NOTE_RE.match(line):
                note_uses.extend(NOTE_USE_RE.findall(line))
        for fid in sorted(set(note_uses) - set(defs)):
            add("warning", path, "unresolved_footnote", fid)
        for fid in sorted(set(defs) - set(note_uses)):
            add("warning", path, "unused_footnote", fid)
        for match in LINK_RE.finditer(body):
            dest = match.group(1).strip().split(" ")[0].strip("<>").strip('"').strip("'")
            dest = unquote(dest.split("#", 1)[0].split("?", 1)[0])
            if not dest or URL_SCHEME_RE.match(dest) or dest.startswith("//"):
                continue
            target = local_target(rel.as_posix(), dest)
            if target is None or not inside(ROOT, target):
                add("error", path, "escaping_internal_link", dest)
            elif not (ROOT / target).exists():
                add("warning", path, "broken_internal_link", dest)
    # Index coverage: a file can exist on disk yet be invisible to readers.
    for year in ("2023", "2024", "2025", "2026", "international"):
        index = ROOT / "incidents" / year / "index.md"
        if not index.is_file():
            add("error", ROOT / "incidents" / "index.md", "year_index_missing", year)
            continue
        lines = index.read_text(encoding="utf-8-sig")
        for f in sorted((ROOT / "incidents" / year).glob("*.md")):
            if f.name != "index.md" and f.name not in lines:
                add("warning", index, "case_not_in_year_index", f.name)
    return {
        "files_scanned": len(docs), "concept_count": concept_count, "kind_counts": dict(by_kind),
        "incident_counts": dict(domestic),
        "domestic_total": sum(domestic[k] for k in ("2023", "2024", "2025", "2026")),
        "international_total": domestic["international"],
        "errors": errors, "warnings": warnings, "incident_inventory": qa,
        "warning_types": dict(Counter(x["code"] for x in warnings)),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-out", type=Path, help="optional machine-readable report")
    parser.add_argument("--strict", action="store_true", help="fail on structural errors")
    args = parser.parse_args()
    result = check()
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Markdown files:", result["files_scanned"], "OKF concepts:", result["concept_count"])
    print("Domestic by year:", {k: result["incident_counts"].get(k, 0) for k in ("2023", "2024", "2025", "2026")})
    print("International:", result["international_total"])
    print("Structural errors:", len(result["errors"]))
    print("Items to review:", len(result["warnings"]), result["warning_types"])
    for item in result["errors"]:
        print("ERROR", item["path"], item["code"], item["detail"])
    for item in result["warnings"]:
        print("REVIEW", item["path"], item["code"], item["detail"])
    return 1 if args.strict and result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
