import unittest

from agent import audit


class TestSecretRotationOverdueAudit(unittest.TestCase):
    def test_flags_privileged_far_overdue(self):
        findings = audit([{"name": "s1", "age_days": 200, "rotation_policy_days": 90, "is_privileged": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_policy(self):
        findings = audit([{"name": "s1", "age_days": 10, "rotation_policy_days": 90}])
        self.assertEqual(findings, [])

    def test_medium_for_mildly_overdue(self):
        findings = audit([{"name": "s1", "age_days": 100, "rotation_policy_days": 90}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
