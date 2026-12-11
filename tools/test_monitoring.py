import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from build_site_catalog import ROOT
from build_monitoring import derive, load_events, markdown, POLICY, EVENTS, JST
from datetime import datetime


class MonitoringTests(unittest.TestCase):
    def test_full_corpus(self):
        data = derive(ROOT, datetime.now(JST).date())
        paths = {p.relative_to(ROOT).as_posix() for p in (ROOT / "incidents").rglob("*.md")
                 if p.name != "index.md" and len(p.relative_to(ROOT).parts) == 3}
        self.assertEqual(paths, {r["path"] for r in data["incidents"]})
        self.assertEqual(len(paths), len(data["incidents"]))
        for scope, counts in data["counts"].items():
            for field in ("priority", "latest_result", "freshness", "action"):
                self.assertEqual(sum(counts[field].values()), counts["total"], (scope, field))

    def test_historical_migration(self):
        data = derive(ROOT, datetime.now(JST).date())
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
            policy["migration"]["legacy_paths"] = ["incidents/2025/a.md"]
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
            self.assertIn("一次資料を再取得", markdown(derive(root, date(2026, 12, 1))))
            # Even an incomplete attempt cannot appear before its recorded date (JST).
            e["recorded_at"] = "2026-12-01T15:00:00Z"
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "recorded after as-of date"):
                derive(root, date(2026, 12, 1))
            self.assertEqual(derive(root, date(2026, 12, 2))["incidents"][0]["action"], "retry_evidence")
            e["recorded_at"] = "2026-12-01T12:00:00+09:00"
            e["checked_at"] = e["recorded_at"]
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_events(root, {p})
            # A new check may not be published with a partial event, or without a completed event.
            e["checked_at"] = None
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            original = (root / p).read_text(encoding="utf-8")
            (root / p).write_text(original.replace("2026-10-01T12:00:00+09:00", "2026-12-01T12:00:00+09:00"), encoding="utf-8")
            with self.assertRaises(ValueError):
                derive(root, date(2026, 12, 1))
            e.update(result="no_material_change", checked_at=e["recorded_at"], sources=["https://example.org/official"])
            (root / EVENTS).write_text(json.dumps(e), encoding="utf-8")
            r = derive(root, date(2026, 12, 1))["incidents"][0]
            self.assertEqual((r["latest_result"], r["freshness"]), ("no_material_change", "not_due"))
            # A newer recording must not silently rewind the previous confirmed instant,
            # even when an incomplete attempt lies between them. Compare instants, not strings.
            middle = dict(e, result="partial", checked_at=None, recorded_at="2026-12-01T13:00:00+09:00")
            latest = dict(e, checked_at="2026-12-01T02:59:59Z", recorded_at="2026-12-01T14:00:00+09:00")
            def ledger():
                return "\n".join(map(json.dumps, (e, middle, latest)))
            (root / EVENTS).write_text(ledger(), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "moves backwards"):
                load_events(root, {p})
            latest["checked_at"] = "2026-12-01T03:00:00Z"
            (root / EVENTS).write_text(ledger(), encoding="utf-8")
            self.assertEqual(len(load_events(root, {p})[p]), 3)
            policy["migration"]["legacy_paths"] = []
            (root / POLICY).write_text(json.dumps(policy), encoding="utf-8")
            (root / p).write_text(original, encoding="utf-8")
            (root / EVENTS).write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                derive(root, date(2026, 12, 1))


if __name__ == "__main__":
    unittest.main()
