#!/usr/bin/env python3
"""Render the public Markdown corpus to stable, navigable static HTML."""
from __future__ import annotations

import argparse
import html
import posixpath
import re
import unicodedata
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import mistune

from build_site_catalog import ROOT, SCAN_DIRS, parse_front_matter, reader_path
from okf import is_concept, lifecycle, trust_tier, stale_value, local_target, source_entries
from build_monitoring import MONITOR, derive, markdown as monitoring_markdown, JST
from knowledge_review import REVIEW, public_paths, derive as derive_reviews, markdown as review_markdown
from datetime import datetime
import json

REPO = "https://github.com/4i7/Denno-Watch"
LABELS = {"incidents": "インシデント", "analysis": "横断分析", "methodology": "記録基準", "internal": "公開監査・保守記録"}
LIBRARY = "_library.md"  # reserved virtual document, generated from the source inventory


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def page_url(path: str) -> str:
    return reader_path(Path(path))


def relative_url(source: str, target: str) -> str:
    return quote(posixpath.relpath(target, posixpath.dirname(page_url(source))), safe="/")


def slug(text: str) -> str:
    return "".join(
        "-" if c.isspace() else c
        for c in text.lower().strip()
        if c.isspace() or c in "-_" or unicodedata.category(c)[0] in "LMN"
    ) or "section"


class ReaderRenderer(mistune.HTMLRenderer):
    def __init__(self, path: str, paths: set[str], title: str):
        super().__init__(escape=True)
        self.path = path
        self.paths = paths
        self.title = title
        self.headings: list[tuple[int, str, str]] = []
        self.used_ids: set[str] = set()
        self.references: dict[int, int] = {}
        self.heading_offset = 1

    def resolve(self, url: str) -> str:
        parts = urlsplit(url)
        raw_path = unquote(parts.path)
        target = None
        if parts.scheme in ("http", "https"):
            for host, prefix in (("github.com", "/4i7/Denno-Watch/blob/main/"),
                                 ("raw.githubusercontent.com", "/4i7/Denno-Watch/main/")):
                if parts.netloc.lower() == host and raw_path.startswith(prefix):
                    target = raw_path[len(prefix):]
                    break
        elif not parts.scheme and not parts.netloc and raw_path:
            target = local_target(self.path, url)
        if target is not None and target not in self.paths and target.rstrip("/") + "/index.md" in self.paths:
            target = target.rstrip("/") + "/index.md"
        if target in self.paths:
            result = relative_url(self.path, page_url(target))
            if parts.fragment:
                result += "#" + quote(unquote(parts.fragment), safe="-_")
            return result
        if target is not None and not target.startswith(("../", "/")):
            if target.lower().endswith(".md"):
                return f"{REPO}/blob/main/{quote(target, safe='/')}"
            if not parts.scheme and not parts.netloc:
                return f"{REPO}/blob/main/{quote(target, safe='/')}" + (f"#{parts.fragment}" if parts.fragment else "")
        if not parts.scheme and not parts.netloc and raw_path and target is None:
            return "#article-body"  # external local path is not a readable bundle resource
        return url

    def link(self, text: str, url: str, title: str | None = None) -> str:
        return super().link(text, self.resolve(url), title)

    def image(self, text: str, url: str, title: str | None = None) -> str:
        # No remote tracking images or active data URLs are loaded.
        return super().link("画像: " + text, self.resolve(url), title)

    def heading(self, text: str, level: int, **attrs: object) -> str:
        plain = html.unescape(re.sub(r"<[^>]*>", "", text))
        base = slug(plain)
        if base.startswith(("fn-", "fnref-", "reader-")):
            base = "heading-" + base
        anchor = base
        n = 1
        while anchor in self.used_ids:
            anchor = f"{base}-{n}"
            n += 1
        first = not self.headings
        self.used_ids.add(anchor)
        self.headings.append((level, anchor, plain))
        if first and level == 1 and plain == self.title:
            self.heading_offset = 0
            return f'<span id="{esc(anchor)}"></span>\n'
        return super().heading(text, max(2, min(level + self.heading_offset, 6)), id=anchor)

    def table(self, text: str) -> str:
        return '<div class="table-scroll" role="region" aria-label="表" tabindex="0"><table>\n' + text + '</table></div>\n'

    def footnote_ref(self, key: str, index: int) -> str:
        occurrence = self.references.get(index, 0) + 1
        self.references[index] = occurrence
        ref = f"fnref-{index}" + (f"-{occurrence}" if occurrence > 1 else "")
        return f'<sup class="footnote-ref" id="{ref}"><a href="#fn-{index}" aria-label="出典 {index}">{index}</a></sup>'

    def footnote_item(self, text: str, key: str, index: int) -> str:
        back = " ".join(
            f'<a href="#fnref-{index}{("-" + str(n)) if n > 1 else ""}" aria-label="参照箇所 {n} に戻る">↩{n if n > 1 else ""}</a>'
            for n in range(1, self.references.get(index, 1) + 1)
        )
        return f'<li id="fn-{index}">{text}<span class="footnote-back">{back}</span></li>'

    def footnotes(self, text: str) -> str:
        return '<section class="footnotes" aria-label="出典・脚注"><h2 id="reader-footnotes">出典・脚注</h2><ol>' + text + '</ol></section>'


def render_page(path: str, raw: str, paths: set[str], *, generated: bool = False, review: dict | None = None) -> str:
    meta, body = parse_front_matter(raw.lstrip("\ufeff"))
    first = re.search(r"^#\s+(.+?)\s*$", body, re.M)
    title = str(meta.get("title") or (first.group(1) if first else Path(path).stem))
    renderer = ReaderRenderer(path, paths, title)
    markdown = mistune.create_markdown(renderer=renderer, escape=True,
        plugins=["table", "footnotes", "strikethrough", "task_lists", "url"])
    content = markdown(body)
    root = relative_url(path, "index.html")
    styles = relative_url(path, "styles.css")
    theme = relative_url(path, "theme.js")
    index = relative_url(path, page_url("index.md"))
    library = relative_url(path, page_url(LIBRARY))
    group = path.split("/")[0]
    label = LABELS.get(group, "サイト案内")
    group_index = f"{group}/index.md"
    group_link = (f'<a href="{esc(relative_url(path, page_url(group_index)))}">{esc(label)}</a>'
                  if group_index in paths else esc(label))
    original = f"{REPO}/blob/main/{quote(path, safe='/')}"
    toc = "".join(
        f'<li class="depth-{min(level, 3)}"><a href="#{esc(quote(anchor, safe="-_"))}">{esc(text)}</a></li>'
        for level, anchor, text in renderer.headings if level <= 3
    )
    if renderer.references:
        toc += '<li><a href="#reader-footnotes">出典・脚注</a></li>'
    if not toc:
        toc = '<li>この文書に見出しはありません。</li>'
    incident = meta.get("incident") or {}
    facts = []
    for key, name in (("latest_public_update", "最新公表日"), ("public_record_checked_at", "一次資料の最終確認")):
        if key in incident:
            facts.append(f"<span>{name}: {esc(incident[key])}</span>")
    provenance = ""
    if is_concept(path, meta):
        facts.append(f'<span>文書状態: {esc(lifecycle(meta))}</span>')
        trust = {"unverified": "未検証", "machine-confirmed": "機械確認", "human-reviewed": "人間による確認"}[trust_tier(meta)]
        facts.append(f'<span>OKF信頼区分: {esc(trust)}</span>')
        stale, malformed = stale_value(meta)
        if stale is not None:
            facts.append(f'<span data-okf-stale="{esc(stale)}" data-okf-malformed="{str(malformed).lower()}">OKF再確認期限: {esc(stale)}' + ("（不正な日時）" if malformed else "") + "</span>")
        else:
            facts.append("<span>OKF再確認期限: 未設定</span>")
        if lifecycle(meta) == "deprecated" and isinstance(meta.get("superseded_by"), str):
            target = local_target(path, meta["superseded_by"])
            if target in paths:
                facts.append(f'<span><a href="{esc(renderer.resolve(meta["superseded_by"]))}">後継文書</a></span>')
        sources = []
        for entry in source_entries(meta):
            resource = entry["resource"]
            href = renderer.resolve(resource) if local_target(path, resource) in paths else resource if urlsplit(resource).scheme in {"http", "https"} else None
            label = esc(entry.get("title") or resource)
            link = f'<a href="{esc(href)}">{label}</a>' if href else label + " — " + esc(resource)
            author = f' / {esc(entry["author"])}' if entry.get("author") else ""
            sid = f'[{esc(entry["id"])}] ' if entry.get("id") else ""
            sources.append(f"<li>{sid}{link}{author}</li>")
        if sources:
            provenance = '<details><summary>OKF出典・来歴</summary><ul>' + "".join(sources) + "</ul></details>"
    review_html = ""
    review_script = relative_url(path, "review.js")
    if review is not None:
        last = review["lastAttempt"]
        completed = review["lastCompleteAt"] or "記録なし"
        expires = review["expiresAt"] or ""
        review_url = relative_url(path, page_url(REVIEW))
        details = ""
        if last:
            evidence = "".join(
                f'<li><a href="{esc(e["url"])}" target="_blank" rel="noopener noreferrer">{esc(e["url"])}</a> — {esc(e["finding"])}</li>'
                for e in last["evidence"]
            )
            details = (f'<details><summary>最新試行の根拠・確認範囲</summary><p>{esc(last["attempted_at"])} / {esc(last["reviewer"])} / {esc(last["result"])}</p>'
                       f'<p>{esc(last["findings"])}</p><p>反証・適用限界の検討: {esc(last.get("countercheck", "記録なし"))}</p><p>限界: {esc(last["limits"])}</p><ul>{evidence}</ul></details>')
        review_html = (f'<section class="review-panel" aria-label="知見再検証">'
                       f'<strong data-review-state="{esc(review["state"])}" data-review-expires="{esc(expires)}">{esc(review["label"])}</strong>'
                       f'<p>最終完全レビュー: {esc(completed)} ／ 次回期限: {esc(expires or "未設定")}</p>'
                       f'<p>再検証周期: {review["intervalDays"]}日（{esc(review["reviewReason"])}）・重要な変化があれば前倒し</p>'
                       f'<p>AIによる根拠・知見の再評価。独立検証や正確性の保証ではありません。 <a href="{esc(review_url)}">全資料の再検証台帳</a></p>{details}</section>')
    description = str(meta.get("description") or "")
    # Preserve all fields, unused footnotes, and unsupported syntax locally.
    raw_details = "" if generated else f'<details><summary>記録メタデータ・Markdown原文</summary><pre>{esc(raw)}</pre></details>'
    source_link = "" if generated else f'<a href="{esc(original)}" target="_blank" rel="noopener noreferrer">GitHubで正本・変更履歴を確認（外部）</a>'
    return f"""<!doctype html>
<html lang="ja" data-theme="auto">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark"><title>{esc(title)} — Denno Watch</title>
<link rel="stylesheet" href="{esc(styles)}"></head>
<body><a class="skip-link" href="#article-body">本文へ移動</a>
<header class="topbar"><div class="topbar-inner">
<a class="brand" href="{esc(root)}"><span class="brand-mark" aria-hidden="true">DW</span><span><strong>Denno Watch</strong><small>Cyber Incident Knowledge Browser</small></span></a>
<nav class="topnav" aria-label="サイト案内"><a href="{esc(root)}#browser-title">ナレッジ検索</a><a href="{esc(library)}">全資料一覧</a><a href="{esc(relative_url(path, page_url(MONITOR)))}">更新・確認台帳</a>
<button id="theme-toggle" class="icon-button" type="button" aria-label="表示テーマを切り替える">◐</button></nav>
</div></header>
<main class="read-main">
<nav class="read-breadcrumb" aria-label="パンくず"><a href="{esc(root)}">ホーム・検索</a><span aria-hidden="true">/</span>{group_link}</nav>
<header class="read-header"><p class="eyebrow">{esc(label)}</p><h1>{esc(title)}</h1>
<p>{esc(description)}</p><div class="read-meta">{''.join(facts)}</div></header>
{review_html}
<div class="read-layout"><article class="read-content" id="article-body">{content}{provenance}{raw_details}</article>
<aside class="read-toc" aria-label="文書内の目次"><h2>このページの目次</h2><ul>{toc}</ul></aside></div>
<nav class="read-footer" aria-label="文書の移動"><a href="{esc(root)}#browser-title">ナレッジ検索へ</a><a href="{esc(index)}">全体索引</a><a href="{esc(library)}">全資料一覧</a>{source_link}</nav>
</main><script src="{esc(theme)}" defer></script><script src="{esc(review_script)}" defer></script></body></html>
"""


def build_library(root: Path, paths: set[str]) -> str:
    # All entries come from the same source inventory as the page generator.
    # Escape Markdown metacharacters in titles; the URL is percent encoded.
    groups: dict[str, list[tuple[str, str]]] = {}
    for path in sorted(paths):
        meta, body = parse_front_matter((root / path).read_text(encoding="utf-8-sig"))
        heading = re.search(r"^#\s+(.+?)\s*$", body, re.M)
        title = str(meta.get("title") or (heading.group(1) if heading else path))
        title = re.sub(r"([\\\[\]*_<>`])", r"\\\1", title).replace("\n", " ")
        group = path.split("/")[0]
        if group == "incidents":
            group = "incidents/" + path.split("/")[1] if path.count("/") >= 2 else "incidents"
        elif "/" not in path:
            group = "root"
        groups.setdefault(group, []).append((path, title))
    lines = ["# 全資料一覧", "", f"公開Markdown {len(paths)} 文書から自動生成しています。"
             " インシデントのほか、分析、記録基準、公開監査記録も含むため、事件数とは異なります。", ""]
    for group, entries in sorted(groups.items()):
        label = LABELS.get(group, "サイト案内" if group == "root" else group.replace("incidents/", "インシデント / "))
        lines.extend([f"## {label}（{len(entries)}文書）", ""])
        lines.extend(f"- [{title}]({quote(path, safe='/')})" for path, title in entries)
        lines.append("")
    return "\n".join(lines)


def build(root: Path, output: Path) -> int:
    paths = public_paths(root)
    if not paths:
        raise ValueError("No public Markdown documents")
    if LIBRARY in paths or MONITOR in paths or REVIEW in paths:
        raise ValueError(f"{LIBRARY} is reserved for the generated library")
    reviews = derive_reviews(root)
    by_path = {r['path']: r for r in reviews['documents']}
    for path in sorted(paths):
        page = output / page_url(path)
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(render_page(path, (root / path).read_text(encoding="utf-8"), paths, review=by_path[path]), encoding="utf-8")
    library = output / page_url(LIBRARY)
    library.write_text(render_page(LIBRARY, build_library(root, paths), paths, generated=True), encoding="utf-8")
    monitoring = derive(root, datetime.now(JST).date())
    (output / page_url(MONITOR)).write_text(render_page(MONITOR, monitoring_markdown(monitoring), paths, generated=True), encoding="utf-8")
    (output / "monitoring.json").write_text(json.dumps(monitoring, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / page_url(REVIEW)).write_text(render_page(REVIEW, review_markdown(reviews), paths, generated=True), encoding="utf-8")
    (output / "knowledge-reviews.json").write_text(json.dumps(reviews, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("knowledge reviews:", json.dumps({"total": reviews["total"], "counts": reviews["counts"]}, ensure_ascii=False))
    print("monitoring:", json.dumps(monitoring["counts"], ensure_ascii=False))
    print(f"reader: {len(paths)} source pages + generated library and monitoring")
    return len(paths)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "site")
    args = parser.parse_args()
    build(ROOT, args.output)


if __name__ == "__main__":
    main()
