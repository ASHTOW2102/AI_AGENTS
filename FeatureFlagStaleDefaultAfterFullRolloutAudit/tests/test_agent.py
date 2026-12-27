import unittest

from agent import audit


class TestFeatureFlagStaleDefaultAfterFullRolloutAudit(unittest.TestCase):
    def test_critical_path_stale_default_is_high(self):
        findings = audit([{
            "flag_name": "new-checkout-flow",
            "rollout_percentage": 100,
            "days_at_full_rollout": 120,
            "code_default_matches_old_behavior": True,
            "is_critical_path": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_default_updated(self):
        findings = audit([{
            "flag_name": "new-checkout-flow",
            "rollout_percentage": 100,
            "days_at_full_rollout": 120,
            "code_default_matches_old_behavior": False,
            "is_critical_path": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
