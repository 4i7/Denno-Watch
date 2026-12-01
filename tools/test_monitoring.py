import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from build_site_catalog import ROOT
from build_monitoring import derive, load_events, POLICY, EVENTS


class MonitoringTests(unittest.TestCase):
    def test_full_corpus(self):
        data = derive(ROOT, date.today())
        paths = {p.relative_to(ROOT).as_posix() for p in (ROOT / "incidents").rglob("*.md")
                 if p.name != "index.md" and len(p.relative_to(ROOT).parts) == 3}
        self.assertEqual(paths, {r["path"] for r in data["incidents"]})
        self.assertEqual(len(paths), len(data["incidents"]))
        for scope, counts in data["counts"].items():
            for field in ("priority", "latest_result", "freshness", "action"):
                self.assertEqual(sum(counts[field].values()), counts["total"], (scope, field))

    def test_historical_migration(self):
        data = derive(ROOT, date.today())
        by_path = {r["path"]: r for r in data["incidents"]}
        times = by_path["incidents/2026/times-car-web-breach.md"]
        self.assertIn("partial", [e["result"] for e in times["history"]])
        self.assertIsNone(next(e["checked_at"] for e in times["history"] if e["result"] == "partial"))
        self.assertTrue(any(r["history"] for r in data["incidents"]))

    def test_freshness_and_blocked_are_independent(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / POLICY).parent.mkdir(parents=True)
            (root / POLICY).write_text((ROOT / POLICY).read_text(encoding="utf-8"), encoding="utf-8")
            policy = json.loads((root / POLICY).read_text(encoding="utf-8"))
            policy["overrides"] = {}
            (root / POLICY).write_text(json.dumps(policy), encoding="utf-8")
            p = "incidents/2025/a.md"
            (root / p).parent.mkdir(parents=True)
            (root / p).write_text('---\ntype: Cybersecurity Incident\ntitle: example\nincident:\n  incident_status: public_report_closed\n  public_record_checked_at: "2026-10-01T12:00:00+09:00"\n---\n', encoding="utf-8")
            (root / EVENTS).write_text("", encoding="utf-8")
            r = derive(root, date(2026, 12, 1))["incidents"][0]
            self.assertEqual((r["priority"], r["latest_result"], r["freshness"], r["action"]),
                             ("P3", "legacy_check", "not_due", "scheduled"))
            audit = "internal/audit/a.md"
            (root / audit).parent.mkdir(parents=True)
            (root / audit).write_text("# audit", encoding="utf-8")
            e = {"path": p, "recorded_at": "2026-12-01T12:00:00+09:00", "result": "partial",
                 "checked_at": None, "audit": audit, "detail": "blocked", "sources": []}
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            r = derive(root, date(2026, 12, 1))["incidents"][0]
            self.assertEqual((r["latest_result"], r["freshness"], r["action"]), ("partial", "not_due", "retry_evidence"))
            e["checked_at"] = e["recorded_at"]
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_events(root, {p})


if __name__ == "__main__":
    unittest.main()
