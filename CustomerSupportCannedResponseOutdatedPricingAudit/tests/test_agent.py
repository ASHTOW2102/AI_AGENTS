import unittest

from agent import audit


class TestCustomerSupportCannedResponseOutdatedPricingAudit(unittest.TestCase):
    def test_heavily_used_mismatch_is_high(self):
        findings = audit([{
            "macro_name": "enterprise-plan-pricing",
            "quotes_specific_price_or_plan_detail": True,
            "matches_current_pricing_page": False,
            "usage_count_last_30_days": 120,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_matches(self):
        findings = audit([{
            "macro_name": "enterprise-plan-pricing",
            "quotes_specific_price_or_plan_detail": True,
            "matches_current_pricing_page": True,
            "usage_count_last_30_days": 120,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
