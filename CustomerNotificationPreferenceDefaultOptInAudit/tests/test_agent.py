import unittest

from agent import audit


class TestCustomerNotificationPreferenceDefaultOptInAudit(unittest.TestCase):
    def test_marketing_channel_required_consent_region_is_high(self):
        findings = audit([{
            "channel_name": "sms-promotions",
            "defaults_existing_customers_opted_in": True,
            "requires_affirmative_consent_in_region": True,
            "affected_customer_count": 200000,
            "is_marketing_channel": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_opt_in_not_defaulted(self):
        findings = audit([{
            "channel_name": "sms-promotions",
            "defaults_existing_customers_opted_in": False,
            "requires_affirmative_consent_in_region": True,
            "affected_customer_count": 200000,
            "is_marketing_channel": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
