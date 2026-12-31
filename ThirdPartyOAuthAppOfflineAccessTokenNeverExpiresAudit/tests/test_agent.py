import unittest

from agent import audit


class TestThirdPartyOAuthAppOfflineAccessTokenNeverExpiresAudit(unittest.TestCase):
    def test_sensitive_scope_not_revoked_is_high(self):
        findings = audit([{
            "integration_name": "crm-sync-app",
            "has_offline_access_refresh_token": True,
            "token_revoked_on_uninstall": False,
            "periodic_reauthorization_required": False,
            "scope_includes_sensitive_data": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_revoked_and_reauth_required(self):
        findings = audit([{
            "integration_name": "crm-sync-app",
            "has_offline_access_refresh_token": True,
            "token_revoked_on_uninstall": True,
            "periodic_reauthorization_required": True,
            "scope_includes_sensitive_data": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
