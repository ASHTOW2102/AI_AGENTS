import unittest

from agent import audit


class TestUserSessionConcurrencyLimitMissingAudit(unittest.TestCase):
    def test_flags_privileged_without_limit(self):
        findings = audit([{"name": "a1", "concurrent_sessions": 3, "max_allowed_sessions": 0, "is_privileged_account": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_limit(self):
        findings = audit([{"name": "a1", "concurrent_sessions": 3, "max_allowed_sessions": 5, "is_privileged_account": True}])
        self.assertEqual(findings, [])

    def test_medium_for_many_sessions_no_limit(self):
        findings = audit([{"name": "a1", "concurrent_sessions": 15, "max_allowed_sessions": 0, "is_privileged_account": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
