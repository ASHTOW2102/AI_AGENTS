import unittest

from agent import audit


class TestAPIClientSDKVersionFragmentationAudit(unittest.TestCase):
    def test_flags_high_traffic_old_sdk(self):
        findings = audit([{"name": "a1", "oldest_active_sdk_age_months": 48, "pct_traffic_on_oldest_sdk": 8}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_recent_sdk(self):
        findings = audit([{"name": "a1", "oldest_active_sdk_age_months": 6, "pct_traffic_on_oldest_sdk": 8}])
        self.assertEqual(findings, [])

    def test_medium_for_low_traffic_old_sdk(self):
        findings = audit([{"name": "a1", "oldest_active_sdk_age_months": 48, "pct_traffic_on_oldest_sdk": 1}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
