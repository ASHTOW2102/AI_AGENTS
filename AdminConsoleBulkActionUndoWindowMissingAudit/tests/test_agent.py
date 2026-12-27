import unittest

from agent import audit


class TestAdminConsoleBulkActionUndoWindowMissingAudit(unittest.TestCase):
    def test_large_destructive_no_confirmation_is_high(self):
        findings = audit([{
            "action_name": "bulk-suspend-users",
            "is_destructive": True,
            "has_undo_window": False,
            "requires_typed_confirmation": False,
            "max_affected_records_per_run": 5000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_undo_window(self):
        findings = audit([{
            "action_name": "bulk-suspend-users",
            "is_destructive": True,
            "has_undo_window": True,
            "requires_typed_confirmation": False,
            "max_affected_records_per_run": 5000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
