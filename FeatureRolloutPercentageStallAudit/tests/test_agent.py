import unittest

from agent import audit


class TestFeatureRolloutPercentageStallAudit(unittest.TestCase):
    def test_flags_long_stall(self):
        findings = audit([{"name": "r1", "current_pct": 25, "days_since_last_increase": 90, "target_pct": 100}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_complete(self):
        findings = audit([{"name": "r1", "current_pct": 100, "days_since_last_increase": 90, "target_pct": 100}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_stall(self):
        findings = audit([{"name": "r1", "current_pct": 25, "days_since_last_increase": 25, "target_pct": 100}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_recent_increase(self):
        findings = audit([{"name": "r1", "current_pct": 25, "days_since_last_increase": 3, "target_pct": 100}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
