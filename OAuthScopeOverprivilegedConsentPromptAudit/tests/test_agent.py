import unittest

from agent import audit


class TestOAuthScopeOverprivilegedConsentPromptAudit(unittest.TestCase):
    def test_unused_write_scope_many_users_is_high(self):
        findings = audit([{
            "app_name": "calendar-sync-app",
            "requested_scopes": ["calendar.read", "contacts.write", "drive.write"],
            "scopes_actually_used": ["calendar.read"],
            "unused_scope_includes_write_access": True,
            "active_user_count": 5000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fully_used(self):
        findings = audit([{
            "app_name": "calendar-sync-app",
            "requested_scopes": ["calendar.read"],
            "scopes_actually_used": ["calendar.read"],
            "unused_scope_includes_write_access": True,
            "active_user_count": 5000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
