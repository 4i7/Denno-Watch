#!/usr/bin/env python3
"""Validate rendering, corpus coverage, and internal navigation."""
from __future__ import annotations

import json
import unittest
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

from build_reader import ROOT, LIBRARY, MONITOR, REVIEW, page_url, public_paths, render_page


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = []
        self.links = []
        self.tags = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        data = dict(attrs)
        if "id" in data:
            self.ids.append(data["id"])
        if tag == "a" and "href" in data:
            self.links.append(data["href"])


class ReaderTests(unittest.TestCase):
    def test_rendered_features_and_safety(self):
        path = "analysis/a.md"
        raw = """# 記事

## 日本語 の目次

[隣の事例](../incidents/2026/b.md#事例)
[ルート指定](/incidents/2026/b.md)
[ディレクトリ](/incidents/2026/)
[同じリポジトリ](https://github.com/4i7/Denno-Watch/blob/main/incidents/2026/b.md)
[一次資料](https://example.org/report)
<script>alert(1)</script>
[危険](javascript:alert%281%29)
文献[^source]、再参照[^source]。

| 項目 | 値 |
| --- | --- |
| 被害 | 不明 |

~~~yaml
example: value
~~~

[^source]: https://example.org/source
"""
        parsed = Page(render_page(path, raw, {path, "incidents/2026/b.md", "incidents/2026/index.md", "index.md"}))
        self.assertIn("../incidents/2026/b.html#%E4%BA%8B%E4%BE%8B", parsed.links)
        self.assertIn("../incidents/2026/b.html", parsed.links)
        self.assertIn("https://example.org/report", parsed.links)
        self.assertIn("../incidents/2026/index.html", parsed.links)
        self.assertIn("https://example.org/source", parsed.links)
        self.assertIn("日本語-の目次", parsed.ids)
        self.assertIn("table", parsed.tags)
        self.assertIn("pre", parsed.tags)
        self.assertEqual(parsed.tags.count("script"), 2)
        self.assertFalse(any(link.lower().startswith("javascript:") for link in parsed.links))
        self.assertEqual(len(parsed.ids), len(set(parsed.ids)))
        self.assertIn("#fn-1", parsed.links)
        self.assertIn("#fnref-1-2", parsed.links)

    def test_all_documents_and_local_links(self):
        site = ROOT / "site"
        paths = public_paths(ROOT)
        catalog = json.loads((site / "catalog.json").read_text(encoding="utf-8"))
        self.assertTrue(paths)
        for doc in catalog["documents"]:
            self.assertIn(doc["path"], paths)
            self.assertEqual(doc["readerPath"], page_url(doc["path"]))
        pages = {page_url(p) for p in paths} | {page_url(LIBRARY), page_url(MONITOR), page_url(REVIEW)}
        self.assertEqual(pages, {p.relative_to(site).as_posix() for p in (site / "read").rglob("*.html")})
        parsed_pages = {name: Page((site / name).read_text(encoding="utf-8")) for name in pages | {"index.html"}}
        library = parsed_pages[page_url(LIBRARY)]
        for path in paths:
            self.assertIn(page_url(path).removeprefix("read/"), [unquote(link) for link in library.links], path)
        for name, parsed in sorted(parsed_pages.items()):
            self.assertEqual(len(parsed.ids), len(set(parsed.ids)), name)
            file = site / name
            for link in parsed.links:
                u = urlsplit(link)
                if u.scheme or u.netloc:
                    if name == "index.html":
                        self.assertNotRegex(link, r"github\.com/4i7/Denno-Watch/blob/main/.*\.md")
                    continue
                if not u.path:
                    if u.fragment and name != "index.html":
                        self.assertIn(unquote(u.fragment), parsed.ids, f"{name}: {link}")
                    continue
                target = (file.parent / unquote(u.path)).resolve()
                if target.is_dir():
                    target = target / "index.html"
                self.assertTrue(target.is_file(), f"{name}: {link}")
                if u.fragment and target.suffix == ".html":
                    other = parsed_pages[target.relative_to(site).as_posix()]
                    self.assertIn(unquote(u.fragment), other.ids, f"{name}: {link}")


if __name__ == "__main__":
    unittest.main()
