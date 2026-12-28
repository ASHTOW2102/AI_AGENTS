import unittest

from agent import audit


class TestInternalToolSharedServiceAccountAttributionGapAudit(unittest.TestCase):
    def test_destructive_shared_wide_access_is_high(self):
        findings = audit([{
            "tool_name": "admin-data-fixer",
            "uses_shared_service_account": True,
            "logs_per_user_attribution": False,
            "performs_destructive_actions": True,
            "user_count_with_access": 12,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_attributed(self):
        findings = audit([{
            "tool_name": "admin-data-fixer",
            "uses_shared_service_account": True,
            "logs_per_user_attribution": True,
            "performs_destructive_actions": True,
            "user_count_with_access": 12,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
