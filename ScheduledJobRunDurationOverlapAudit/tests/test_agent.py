import unittest

from agent import audit


class TestScheduledJobRunDurationOverlapAudit(unittest.TestCase):
    def test_flags_overrun_without_guard(self):
        findings = audit([{"name": "j1", "interval_minutes": 10, "avg_duration_minutes": 15, "has_overlap_guard": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_guard(self):
        findings = audit([{"name": "j1", "interval_minutes": 10, "avg_duration_minutes": 15, "has_overlap_guard": True}])
        self.assertEqual(findings, [])

    def test_medium_when_approaching_limit(self):
        findings = audit([{"name": "j1", "interval_minutes": 10, "avg_duration_minutes": 9}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
