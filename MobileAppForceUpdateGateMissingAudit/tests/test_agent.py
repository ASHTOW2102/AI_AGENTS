import unittest

from agent import audit


class TestMobileAppForceUpdateGateMissingAudit(unittest.TestCase):
    def test_flags_high_deprecated_usage(self):
        findings = audit([{"name": "a1", "min_supported_version_enforced": False, "pct_users_on_deprecated_api": 15}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_enforced(self):
        findings = audit([{"name": "a1", "min_supported_version_enforced": True, "pct_users_on_deprecated_api": 15}])
        self.assertEqual(findings, [])

    def test_medium_for_low_deprecated_usage(self):
        findings = audit([{"name": "a1", "min_supported_version_enforced": False, "pct_users_on_deprecated_api": 2}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_no_deprecated_usage(self):
        findings = audit([{"name": "a1", "min_supported_version_enforced": False, "pct_users_on_deprecated_api": 0}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
