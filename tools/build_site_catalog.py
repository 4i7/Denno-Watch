#!/usr/bin/env python3
"""Build the Denno Watch browser catalog from OKF-flavoured Markdown.

The Markdown/OKF records remain the source of truth. This script extracts only
reader-facing metadata needed by the static GitHub Pages UI. YAML is parsed
by the same pinned OKF reader as the audit and the HTML renderer.
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from knowledge_review import derive as derive_reviews
from okf import (VERSION, parse_front_matter, is_concept, items, lifecycle, trust_tier,
                 stale_value, source_entries, local_target, visible_path, RESERVED)

ROOT = Path(__file__).resolve().parents[1]
SCAN_DIRS = ("incidents", "analysis", "methodology")
HEADING_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
MARKDOWN_NOISE_RE = re.compile(r"[`*_>#|\[\]{}()]+")
SPACE_RE = re.compile(r"\s+")


def clean_text(value: str) -> str:
    value = re.sub(r"\[\^[^\]]+\]", " ", value)
    value = re.sub(r"https?://\S+", " ", value)
    value = MARKDOWN_NOISE_RE.sub(" ", value)
    return SPACE_RE.sub(" ", value).strip()


def first_paragraph(body: str) -> str:
    for block in re.split(r"\n\s*\n", body):
        candidate = block.strip()
        if not candidate or candidate.startswith("#") or candidate.startswith("|"):
            continue
        if candidate.startswith("[^") or candidate.startswith("-"):
            continue
        cleaned = clean_text(candidate)
        if len(cleaned) >= 24:
            return cleaned[:360]
    return ""


def reader_path(path: Path) -> str:
    """Stable page path for a repository-relative Markdown document."""
    return (Path("read") / path.with_suffix(".html")).as_posix()


def category_for(path: Path) -> str:
    if path.parts[0] == "incidents":
        return "incident"
    if path.parts[0] == "analysis":
        return "analysis"
    return "methodology"


def year_for(path: Path, meta: dict[str, Any]) -> int | None:
    if path.parts[0] == "incidents" and len(path.parts) > 1 and path.parts[1].isdigit():
        return int(path.parts[1])
    incident = meta.get("incident") or {}
    for key in ("first_disclosed_at", "detected_at", "earliest_known_activity"):
        value = str(incident.get(key, ""))
        match = re.match(r"(20\d{2})", value)
        if match:
            return int(match.group(1))
    return None


def document_from(path: Path) -> dict[str, Any]:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    meta, body = parse_front_matter(text)
    incident = meta.get("incident") if isinstance(meta.get("incident"), dict) else {}
    tags = [v for v in items(meta.get("tags")) if isinstance(v, str)]
    stale_after, malformed_stale = stale_value(meta)
    successor = local_target(rel.as_posix(), meta["superseded_by"]) if lifecycle(meta) == "deprecated" and isinstance(meta.get("superseded_by"), str) else None

    heading = HEADING_RE.search(body)
    title = str(meta.get("title") or (heading.group(1).strip() if heading else rel.stem))
    summary = str(meta.get("description") or meta.get("summary") or first_paragraph(body))
    generated = meta.get("generated") if isinstance(meta.get("generated"), dict) else {}

    latest_public_update = incident.get("latest_public_update")
    first_disclosed_at = incident.get("first_disclosed_at")
    generated_at = generated.get("at")
    updated_at = latest_public_update or first_disclosed_at or generated_at

    search_source = " ".join(
        filter(
            None,
            [
                title,
                summary,
                str(incident.get("organization", "")),
                str(incident.get("sector", "")),
                str(incident.get("attack_type", "")),
                str(incident.get("data_sensitivity", "")),
                str(incident.get("downstream_impact", "")),
                " ".join(tags),
                clean_text(body),
            ],
        )
    )

    return {
        "id": rel.as_posix(),
        "path": rel.as_posix(),
        "readerPath": reader_path(rel),
        "category": category_for(rel),
        "year": year_for(rel, meta),
        "type": meta.get("type"),
        "title": title,
        "summary": summary,
        "status": lifecycle(meta),
        "tags": tags,
        "staleAfter": stale_after,
        "malformedStaleAfter": malformed_stale,
        "trustTier": trust_tier(meta),
        "sourceCount": len(source_entries(meta)),
        "supersededBy": successor,
        "generatedAt": generated_at,
        "generatedBy": generated.get("by"),
        "updatedAt": updated_at,
        "incident": {
            "organization": incident.get("organization"),
            "sector": incident.get("sector"),
            "jurisdiction": incident.get("jurisdiction"),
            "incidentStatus": incident.get("incident_status"),
            "attackType": incident.get("attack_type"),
            "earliestKnownActivity": incident.get("earliest_known_activity"),
            "detectedAt": incident.get("detected_at"),
            "firstDisclosedAt": first_disclosed_at,
            "latestPublicUpdate": latest_public_update,
            "dataExposure": incident.get("data_exposure"),
            "dataSensitivity": incident.get("data_sensitivity"),
            "publicRecordCheckedAt": incident.get("public_record_checked_at"),
            "secondaryAbuse": incident.get("secondary_abuse"),
            "availabilityImpact": incident.get("availability_impact"),
            "restorationState": incident.get("restoration_state"),
            "aiRelation": incident.get("ai_relation"),
        }
        if incident
        else None,
        "searchText": clean_text(search_source).casefold(),
    }


def collect_documents() -> list[dict[str, Any]]:
    documents: list[dict[str, Any]] = []
    for dirname in SCAN_DIRS:
        base = ROOT / dirname
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            if not visible_path(rel) or path.name in RESERVED or not path.resolve().is_relative_to(ROOT.resolve()):
                continue
            meta, _ = parse_front_matter(path.read_text(encoding="utf-8"))
            if is_concept(rel, meta):
                documents.append(document_from(path))

    documents.sort(
        key=lambda item: (
            item.get("updatedAt") or "",
            item.get("year") or 0,
            item.get("title") or "",
        ),
        reverse=True,
    )
    return documents


def build_catalog() -> dict[str, Any]:
    documents = collect_documents()
    bundle, _ = parse_front_matter((ROOT / "index.md").read_text(encoding="utf-8"))
    reviews = derive_reviews(ROOT)
    review_by_path = {r['path']: r for r in reviews['documents']}
    for doc in documents:
        r = review_by_path[doc['path']]
        doc['knowledgeReview'] = {k: r[k] for k in ('state', 'label', 'lastCompleteAt', 'expiresAt')}
    counts = {
        "documents": len(documents),
        "incidents": sum(doc["category"] == "incident" for doc in documents),
        "analysis": sum(doc["category"] == "analysis" for doc in documents),
        "methodology": sum(doc["category"] == "methodology" for doc in documents),
    }
    years = sorted({doc["year"] for doc in documents if doc.get("year")}, reverse=True)
    return {
        "schemaVersion": 1,
        "okfVersion": bundle.get("okf_version"),
        "bundle": bundle,
        "generatedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "counts": counts,
        "knowledgeReviews": {"total": reviews["total"], "asOf": reviews["asOf"], "documents": [{k: r[k] for k in ("state", "scope", "expiresAt")} for r in reviews["documents"]]},
        "years": years,
        "documents": documents,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "site" / "catalog.json",
        help="Catalog output path (default: site/catalog.json)",
    )
    args = parser.parse_args()

    catalog = build_catalog()
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        "catalog:",
        catalog["counts"]["documents"],
        "documents ->",
        output.relative_to(ROOT) if output.is_relative_to(ROOT) else output,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
