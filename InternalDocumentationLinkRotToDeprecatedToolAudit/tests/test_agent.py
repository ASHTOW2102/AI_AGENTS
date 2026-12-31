import unittest

from agent import audit


class TestInternalDocumentationLinkRotToDeprecatedToolAudit(unittest.TestCase):
    def test_incident_page_is_high(self):
        findings = audit([{
            "page_name": "database-outage-response",
            "links_to_deprecated_tool": True,
            "deprecated_tool_name": "legacy-metrics-dashboard",
            "page_used_during_onboarding": False,
            "page_used_during_incidents": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_deprecated(self):
        findings = audit([{
            "page_name": "database-outage-response",
            "links_to_deprecated_tool": False,
            "deprecated_tool_name": "",
            "page_used_during_onboarding": False,
            "page_used_during_incidents": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
