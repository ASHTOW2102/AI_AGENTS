import unittest

from agent import audit


class TestFeatureFlagOrphanedTargetingAudit(unittest.TestCase):
    def test_flags_active_flag_with_removed_segment(self):
        findings = audit([{"name": "f1", "targeted_segments": ["beta_users"], "is_active": True}], {"all_users"})
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_segments_exist(self):
        findings = audit([{"name": "f1", "targeted_segments": ["all_users"], "is_active": True}], {"all_users"})
        self.assertEqual(findings, [])

    def test_medium_for_inactive_flag(self):
        findings = audit([{"name": "f1", "targeted_segments": ["beta_users"], "is_active": False}], {"all_users"})
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
