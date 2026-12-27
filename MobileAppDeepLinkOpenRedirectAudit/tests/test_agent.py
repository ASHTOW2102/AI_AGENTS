import unittest

from agent import audit


class TestMobileAppDeepLinkOpenRedirectAudit(unittest.TestCase):
    def test_token_passthrough_no_allowlist_is_high(self):
        findings = audit([{
            "handler_name": "promo-link-handler",
            "forwards_url_parameter_to_webview": True,
            "validates_against_allowlist": False,
            "passes_auth_token_to_target": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_allowlist(self):
        findings = audit([{
            "handler_name": "promo-link-handler",
            "forwards_url_parameter_to_webview": True,
            "validates_against_allowlist": True,
            "passes_auth_token_to_target": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
