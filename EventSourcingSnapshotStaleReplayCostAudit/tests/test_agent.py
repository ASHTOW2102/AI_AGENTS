import unittest

from agent import audit


class TestEventSourcingSnapshotStaleReplayCostAudit(unittest.TestCase):
    def test_flags_hot_path_stale_snapshot(self):
        findings = audit([{"name": "a1", "events_since_last_snapshot": 10000, "snapshot_interval_target": 1000, "is_hot_path": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fresh(self):
        findings = audit([{"name": "a1", "events_since_last_snapshot": 500, "snapshot_interval_target": 1000, "is_hot_path": True}])
        self.assertEqual(findings, [])

    def test_medium_for_coldpath_stale_snapshot(self):
        findings = audit([{"name": "a1", "events_since_last_snapshot": 10000, "snapshot_interval_target": 1000, "is_hot_path": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
