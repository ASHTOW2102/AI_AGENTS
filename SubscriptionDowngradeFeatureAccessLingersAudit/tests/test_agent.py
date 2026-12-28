import unittest

from agent import audit


class TestSubscriptionDowngradeFeatureAccessLingersAudit(unittest.TestCase):
    def test_long_lingering_high_value_is_high(self):
        findings = audit([{
            "customer_id": "cust-2231",
            "billing_tier_updated": True,
            "premium_feature_access_revoked": False,
            "days_since_downgrade": 60,
            "estimated_monthly_revenue_impact": 250.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_revoked(self):
        findings = audit([{
            "customer_id": "cust-2231",
            "billing_tier_updated": True,
            "premium_feature_access_revoked": True,
            "days_since_downgrade": 60,
            "estimated_monthly_revenue_impact": 250.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
