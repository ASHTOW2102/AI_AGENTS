import unittest

from agent import audit


class TestInternalToolAuthenticationBypassAudit(unittest.TestCase):
    def test_flags_destructive_tool_without_auth(self):
        findings = audit([{"name": "t1", "requires_app_level_auth": False, "relies_on_network_trust_only": True, "grants_destructive_actions": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_app_auth(self):
        findings = audit([{"name": "t1", "requires_app_level_auth": True, "relies_on_network_trust_only": True, "grants_destructive_actions": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nondestructive_tool(self):
        findings = audit([{"name": "t1", "requires_app_level_auth": False, "relies_on_network_trust_only": True, "grants_destructive_actions": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
