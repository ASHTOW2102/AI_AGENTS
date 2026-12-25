import unittest

from agent import audit


class TestCustomerChurnRiskSignalIgnoredAudit(unittest.TestCase):
    def test_flags_high_value_decline(self):
        findings = audit([{"name": "a1", "usage_decline_pct_30d": 70, "has_active_save_play": False, "is_high_value": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_save_play(self):
        findings = audit([{"name": "a1", "usage_decline_pct_30d": 70, "has_active_save_play": True, "is_high_value": True}])
        self.assertEqual(findings, [])

    def test_medium_for_standard_account_decline(self):
        findings = audit([{"name": "a1", "usage_decline_pct_30d": 70, "has_active_save_play": False, "is_high_value": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_small_decline(self):
        findings = audit([{"name": "a1", "usage_decline_pct_30d": 10, "has_active_save_play": False, "is_high_value": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
