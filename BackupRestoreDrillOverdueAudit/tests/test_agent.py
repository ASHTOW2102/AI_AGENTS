import unittest

from agent import audit


class TestBackupRestoreDrillOverdueAudit(unittest.TestCase):
    def test_flags_overdue_tier1(self):
        findings = audit([{"name": "s1", "days_since_last_restore_drill": 200, "max_days_between_drills": 90, "is_tier1": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_within_policy(self):
        findings = audit([{"name": "s1", "days_since_last_restore_drill": 30, "max_days_between_drills": 90, "is_tier1": True}])
        self.assertEqual(findings, [])

    def test_medium_for_overdue_non_tier1(self):
        findings = audit([{"name": "s1", "days_since_last_restore_drill": 200, "max_days_between_drills": 90, "is_tier1": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
