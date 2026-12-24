import unittest

from agent import audit


class TestAdminImpersonationAuditLogGapAudit(unittest.TestCase):
    def test_flags_unlogged_write_action(self):
        findings = audit([{"admin": "a1", "logs_admin_identity_while_impersonating": False, "actions_taken": 2, "performed_write_action": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_logged(self):
        findings = audit([{"admin": "a1", "logs_admin_identity_while_impersonating": True, "actions_taken": 2, "performed_write_action": True}])
        self.assertEqual(findings, [])

    def test_medium_for_unlogged_read_action(self):
        findings = audit([{"admin": "a1", "logs_admin_identity_while_impersonating": False, "actions_taken": 2, "performed_write_action": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_no_actions(self):
        findings = audit([{"admin": "a1", "logs_admin_identity_while_impersonating": False, "actions_taken": 0, "performed_write_action": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
