import unittest

from agent import audit


class TestDeadCodeFeatureFlagAudit(unittest.TestCase):
    def test_flags_long_full_rollout(self):
        findings = audit([{"name": "f1", "rollout_percent": 100, "days_at_full_rollout": 120, "still_gates_code": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_partial_rollout(self):
        findings = audit([{"name": "f1", "rollout_percent": 50, "days_at_full_rollout": 120, "still_gates_code": True}])
        self.assertEqual(findings, [])

    def test_low_for_recent_full_rollout(self):
        findings = audit([{"name": "f1", "rollout_percent": 100, "days_at_full_rollout": 40, "still_gates_code": True}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
