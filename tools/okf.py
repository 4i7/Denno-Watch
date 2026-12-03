"""Shared OKF v0.3 reader primitives. No network or computation execution."""
from __future__ import annotations

import posixpath
import re
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

from ruamel.yaml import YAML

VERSION = "0.3"
RESERVED = {"index.md", "log.md"}
DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
DATE_TIME = re.compile(r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-]\d{2}:\d{2})\Z")


def absent(value):
    return value is None or value == "" or value == []


def items(value):
    return [] if absent(value) else value if isinstance(value, list) else [value]


def json_values(value):
    # Native YAML timestamps and dates remain ISO strings in derived JSON.
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: json_values(v) for k, v in value.items()}
    if isinstance(value, list):
        return [json_values(v) for v in value]
    return value


def parse_front_matter(text: str) -> tuple[dict, str]:
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return {}, text
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---"), None)
    if end is None:
        raise ValueError("unterminated YAML frontmatter")
    yaml = YAML(typ="safe", pure=True)
    yaml.version = (1, 2)
    yaml.allow_duplicate_keys = False
    try:
        data = yaml.load("".join(lines[1:end]))
    except Exception as exc:
        raise ValueError(f"invalid YAML frontmatter: {exc}") from exc
    if not isinstance(data, dict) or any(not isinstance(k, str) for k in data):
        raise ValueError("frontmatter must be a YAML mapping with string keys")
    return json_values(data), "".join(lines[end+1:])


def visible_path(path: str) -> bool:
    return not any(part.startswith(".") for part in path.split("/"))


def is_concept(path: str, meta: dict) -> bool:
    return (visible_path(path) and path.endswith(".md")
            and posixpath.basename(path) not in RESERVED
            and isinstance(meta.get("type"), str) and bool(meta["type"].strip()))


def timestamp(value) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        if DATE.fullmatch(value):
            return datetime.fromisoformat(value).replace(tzinfo=timezone.utc)
        if DATE_TIME.fullmatch(value):
            # Normalize the spelling, not the stored evidence.
            result = datetime.fromisoformat(value.replace("Z", "+00:00").replace("z", "+00:00"))
            return result.astimezone(timezone.utc)
    except (ValueError, OverflowError):
        pass
    return None


def trust_tier(meta: dict) -> str:
    generated = meta.get("generated")
    generation = timestamp(generated.get("at")) if isinstance(generated, dict) else None
    # If a generation is present but its timestamp is missing or malformed,
    # there is no evidence that a verification is current.
    if not absent(generated) and generation is None:
        return "unverified"
    actors = []
    for event in items(meta.get("verified")):
        if not isinstance(event, dict):
            continue
        actor, at = event.get("by"), timestamp(event.get("at"))
        if isinstance(actor, str) and actor.strip() and at is not None and (generation is None or at >= generation):
            actors.append(actor)
    if any(a.startswith("human:") and a[6:].strip() for a in actors):
        return "human-reviewed"
    return "machine-confirmed" if actors else "unverified"


def lifecycle(meta: dict) -> str:
    value = meta.get("status")
    return "stable" if absent(value) else str(value)


def stale_value(meta: dict) -> tuple[str | None, bool]:
    value = meta.get("stale_after")
    if absent(value):
        return None, False
    at = timestamp(value)
    return (at.isoformat(), False) if at is not None else (str(value), True)


def local_target(document: str, value: str) -> str | None:
    """Resolve a URI reference lexically. Never read outside the bundle."""
    try:
        parts = urlsplit(value)
    except ValueError:
        return None
    if parts.scheme or parts.netloc or not parts.path:
        return None
    raw = unquote(parts.path)
    if "\\" in raw or "\x00" in raw:
        return None
    target = posixpath.normpath(raw.lstrip("/") if raw.startswith("/") else posixpath.join(posixpath.dirname(document), raw))
    if target == ".." or target.startswith("../") or not visible_path(target):
        return None
    return target


def inside(root: Path, target: str) -> bool:
    return (root / target).resolve().is_relative_to(root.resolve())


def source_entries(meta: dict) -> list[dict]:
    return [e for e in items(meta.get("sources")) if isinstance(e, dict)
            and isinstance(e.get("resource"), str) and e["resource"].strip()]


def path_fields(meta: dict):
    for key in ("resource", "computation", "superseded_by"):
        if isinstance(meta.get(key), str):
            yield key, meta[key]
    for entry in source_entries(meta):
        yield "sources.resource", entry["resource"]
    for key in ("executor", "attester"):
        entry = meta.get(key)
        if isinstance(entry, dict) and isinstance(entry.get("resource"), str):
            yield key + ".resource", entry["resource"]
