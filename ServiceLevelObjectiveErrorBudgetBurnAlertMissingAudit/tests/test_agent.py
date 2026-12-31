import unittest

from agent import audit


class TestServiceLevelObjectiveErrorBudgetBurnAlertMissingAudit(unittest.TestCase):
    def test_fast_burn_low_remaining_is_high(self):
        findings = audit([{
            "service_name": "checkout-api",
            "has_burn_rate_alert": False,
            "current_burn_rate_multiple": 8.0,
            "error_budget_remaining_percent": 20.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_alert(self):
        findings = audit([{
            "service_name": "checkout-api",
            "has_burn_rate_alert": True,
            "current_burn_rate_multiple": 8.0,
            "error_budget_remaining_percent": 20.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
