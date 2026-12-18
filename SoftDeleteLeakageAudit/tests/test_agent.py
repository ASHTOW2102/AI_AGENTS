import unittest

from agent import audit


class TestSoftDeleteLeakageAudit(unittest.TestCase):
    def test_flags_user_facing_leak(self):
        findings = audit([{"name": "q1", "targets_soft_deletable_table": True, "filters_deleted_rows": False, "is_user_facing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_filtered(self):
        findings = audit([{"name": "q1", "targets_soft_deletable_table": True, "filters_deleted_rows": True, "is_user_facing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_leak(self):
        findings = audit([{"name": "q1", "targets_soft_deletable_table": True, "filters_deleted_rows": False, "is_user_facing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
