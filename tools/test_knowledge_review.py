import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from knowledge_review import LEDGER, POLICY, blob_sha, derive, scope_for
from build_monitoring import POLICY as MONITOR_POLICY
from build_site_catalog import ROOT


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for p in ("analysis/a.md", "incidents/2026/b.md", "internal/audit/c.md", "index.md"):
            file = self.root / p
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("# test\n", encoding="utf-8")
        self.ledger = self.root / LEDGER
        self.ledger.parent.mkdir()
        self.ledger.write_text("")
        for path in (POLICY, MONITOR_POLICY):
            dst = self.root / path
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes((ROOT / path).read_bytes())
        (self.root / "incidents/2026/b.md").write_text(
            "---\nincident:\n  incident_status: investigating\n---\n# test\n", encoding="utf-8")
        self.now = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)

    def entry(self, path="analysis/a.md", hours=1, result="supported"):
        return {"path": path, "blob_sha": blob_sha((self.root / path).read_bytes()),
                "attempted_at": (self.now - timedelta(hours=hours)).isoformat(),
                "reviewer": "AI:test", "scope": "current_knowledge", "result": result,
                "evidence": [{"url": "https://example.org/official", "finding": "checked evidence"}],
                "dependencies": {"incidents/2026/b.md": blob_sha((self.root / "incidents/2026/b.md").read_bytes())},
                "findings": "checked claims", "limits": "unpublished information not observed",
                "countercheck": "searched for contrary evidence and tested applicability"}

    def write(self, *events):
        self.ledger.write_text("".join(json.dumps(e) + "\n" for e in events))

    def row(self, path="analysis/a.md", now=None):
        return next(r for r in derive(self.root, now or self.now)["documents"] if r["path"] == path)

    def test_unreviewed_inventory(self):
        data = derive(self.root, self.now)
        self.assertEqual(data["total"], 4)
        self.assertEqual(data["counts"], {"unreviewed": 4})

    def test_valid_and_expiration(self):
        self.write(self.entry(hours=14 * 24 - 1))
        self.assertEqual(self.row()["state"], "current")
        self.assertEqual(self.row()["intervalDays"], 14)
        self.assertEqual(self.row(now=self.now + timedelta(hours=1))["state"], "expired")

    def test_risk_cadence_and_scope(self):
        incident = "incidents/2026/b.md"
        self.assertEqual(self.row(incident)["intervalDays"], 3)
        self.assertEqual(self.row("internal/audit/c.md")["intervalDays"], 180)
        self.assertEqual(self.row("index.md")["intervalDays"], 30)
        (self.root / incident).write_text("---\nincident:\n  incident_status: public_report_closed\n---\n", encoding="utf-8")
        self.assertEqual(self.row(incident)["intervalDays"], 90)
        (self.root / incident).write_text("---\nincident:\n  incident_status: new_unknown_status\n---\n", encoding="utf-8")
        self.assertEqual(self.row(incident)["intervalDays"], 1)

    def test_countercheck_required(self):
        e = self.entry()
        del e["countercheck"]
        self.write(e)
        with self.assertRaises(ValueError):
            self.row()

    def test_changed_self_or_dependency(self):
        self.write(self.entry())
        (self.root / "incidents/2026/b.md").write_text("changed")
        self.assertEqual(self.row()["state"], "changed")
        self.write(self.entry())
        (self.root / "analysis/a.md").write_text("changed")
        self.assertEqual(self.row()["state"], "changed")

    def test_partial_preserves_complete_date(self):
        good, partial = self.entry(hours=2), self.entry(hours=1, result="partial")
        partial["evidence"] = []
        self.write(good, partial)
        row = self.row()
        self.assertEqual(row["state"], "partial")
        self.assertEqual(row["lastCompleteAt"], good["attempted_at"])

    def test_reject_empty_evidence_or_fake_scope(self):
        e = self.entry()
        e["evidence"] = []
        self.write(e)
        with self.assertRaises(ValueError):
            self.row()
        e = self.entry()
        e["scope"] = "navigation"
        self.write(e)
        with self.assertRaises(ValueError):
            self.row()

    def test_operational_scope(self):
        for path in ('AGENTS.md', 'README.md', 'methodology/knowledge-review-standard.md', 'internal/design/example.md'):
            self.assertEqual(scope_for(path), 'navigation')
        self.assertEqual(scope_for('methodology/reporting-standard.md'), 'current_knowledge')

    def test_historical_label(self):
        e = self.entry("internal/audit/c.md")
        e["scope"] = "historical_record"
        self.write(e)
        self.assertEqual(self.row("internal/audit/c.md")["state"], "historical")


if __name__ == "__main__":
    unittest.main()
