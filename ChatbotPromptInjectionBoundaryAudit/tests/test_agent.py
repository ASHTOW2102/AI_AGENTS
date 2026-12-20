import unittest

from agent import audit


class TestChatbotPromptInjectionBoundaryAudit(unittest.TestCase):
    def test_flags_elevated_access_without_delimiter(self):
        findings = audit([{"name": "p1", "delimits_untrusted_content": False, "includes_untrusted_content": True, "has_elevated_tool_access": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_delimiter(self):
        findings = audit([{"name": "p1", "delimits_untrusted_content": True, "includes_untrusted_content": True, "has_elevated_tool_access": True}])
        self.assertEqual(findings, [])

    def test_medium_without_elevated_access(self):
        findings = audit([{"name": "p1", "delimits_untrusted_content": False, "includes_untrusted_content": True, "has_elevated_tool_access": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
