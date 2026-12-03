"""Regression tests for Denno Watch's OKF v0.3 consumer contract."""
import unittest
from datetime import timezone

from okf import (parse_front_matter, items, is_concept, lifecycle, timestamp,
                 trust_tier, stale_value, local_target, source_entries)
from build_reader import render_page


class OKFTests(unittest.TestCase):
    def test_real_yaml_and_extensions(self):
        meta, body = parse_front_matter("""---
type: Unknown Type
tags: 'one, tag'
generated:
  by: agent/v1
  at: 2026-12-01T00:00:00Z
sources: {id: src, resource: ../source.md, x-custom: {nested: yes}}
x-denno-watch-test: {items: [true, 2026]}
description: >-
  Two lines
  of text.
---
# Body
""")
        self.assertEqual(items(meta["tags"]), ["one, tag"])
        self.assertEqual(meta["description"], "Two lines of text.")
        self.assertEqual(source_entries(meta)[0]["x-custom"], {"nested": "yes"})
        self.assertEqual(meta["x-denno-watch-test"]["items"], [True, 2026])
        self.assertTrue(is_concept("a.md", meta))
        for name in ("index.md", "a/log.md", ".hidden/a.md", "x.json"):
            self.assertFalse(is_concept(name, meta))
        self.assertFalse(is_concept("README.md", {}))
        self.assertEqual(body, "# Body\n")
        for invalid in ("---\na: 1\na: 2\n---\n", "---\n- a\n---\n", "---\na: 1\n"):
            with self.assertRaises(ValueError):
                parse_front_matter(invalid)

    def test_current_trust_and_freshness(self):
        meta = {"generated": {"by": "agent/v2", "at": "2026-12-01T09:00:00+09:00"},
                "verified": [{"by": "human:old", "at": "2026-11-30T23:59:59Z"},
                             {"by": "team:ops", "at": "2026-12-01"},
                             {"by": "human:missing"}]}
        self.assertEqual(trust_tier(meta), "machine-confirmed")
        meta["verified"].append({"by": "human:new", "at": "2026-12-01T00:00:00Z"})
        self.assertEqual(trust_tier(meta), "human-reviewed")
        meta["generated"]["at"] = "2026-12-02"
        self.assertEqual(trust_tier(meta), "unverified")
        self.assertEqual(trust_tier({"verified": {"by": "process:test", "at": "2026-12-01"}}), "machine-confirmed")
        self.assertEqual(trust_tier({"generated": {"by": "agent/v2", "at": "broken"}, "verified": meta["verified"]}), "unverified")
        self.assertEqual(timestamp("2026-12-01").tzinfo, timezone.utc)
        self.assertEqual(timestamp("2026-12-01"), timestamp("2026-12-01T09:00:00+09:00"))
        self.assertIsNone(timestamp("2026-12-01T09:00:00"))
        self.assertEqual(stale_value({"stale_after": "2026-12-01"}), ("2026-12-01T00:00:00+00:00", False))
        self.assertEqual(stale_value({"stale_after": "bad"}), ("bad", True))
        self.assertEqual(stale_value({"stale_after": []}), (None, False))
        self.assertEqual(lifecycle({}), "stable")
        self.assertEqual(lifecycle({"status": "internal"}), "internal")

    def test_paths_and_reader(self):
        self.assertEqual(local_target("a/b.md", "../other.md"), "other.md")
        self.assertEqual(local_target("a/b.md", "/c/my%20file.md#x"), "c/my file.md")
        self.assertEqual(local_target("a/b.md", "other.md"), "a/other.md")
        for value in ("../../private.md", "/../private.md", "%2e%2e/%2e%2e/private.md", "https://example.org/x", "/.git/config"):
            self.assertIsNone(local_target("a/b.md", value))
        raw = """---
type: Reference
title: Test
status: deprecated
superseded_by: /other.md
sources: {id: source, resource: /other.md}
verified: {by: 'human:reviewer', at: '2026-12-01'}
stale_after: invalid
---
# Test
"""
        page = render_page("a/b.md", raw, {"a/b.md", "other.md"})
        self.assertIn('href="../other.html">後継文書', page)
        self.assertIn('href="../other.html">/other.md', page)
        self.assertIn("人間による確認", page)
        self.assertIn('data-okf-malformed="true"', page)


if __name__ == "__main__":
    unittest.main()
