import unittest

from agent import audit


class TestCustomerAddressValidationBypassAllowsUndeliverableOrderAudit(unittest.TestCase):
    def test_high_undeliverable_rate_with_cost_is_high(self):
        findings = audit([{
            "checkout_flow_name": "guest-checkout",
            "allows_bypass_of_validation_warning": True,
            "recent_bypass_rate_percent": 8.0,
            "undeliverable_rate_after_bypass_percent": 40.0,
            "average_reshipment_cost": 18.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_bypass_disallowed(self):
        findings = audit([{
            "checkout_flow_name": "guest-checkout",
            "allows_bypass_of_validation_warning": False,
            "recent_bypass_rate_percent": 8.0,
            "undeliverable_rate_after_bypass_percent": 40.0,
            "average_reshipment_cost": 18.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
