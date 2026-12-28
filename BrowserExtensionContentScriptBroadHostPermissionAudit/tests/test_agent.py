import unittest

from agent import audit


class TestBrowserExtensionContentScriptBroadHostPermissionAudit(unittest.TestCase):
    def test_reads_content_many_installs_is_high(self):
        findings = audit([{
            "extension_name": "price-tracker",
            "requests_all_urls_permission": True,
            "functionally_required_domain_count": 3,
            "reads_page_content": True,
            "active_install_count": 50000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_narrow_permission(self):
        findings = audit([{
            "extension_name": "price-tracker",
            "requests_all_urls_permission": False,
            "functionally_required_domain_count": 3,
            "reads_page_content": True,
            "active_install_count": 50000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
