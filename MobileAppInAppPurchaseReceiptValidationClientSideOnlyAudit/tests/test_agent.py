import unittest

from agent import audit


class TestMobileAppInAppPurchaseReceiptValidationClientSideOnlyAudit(unittest.TestCase):
    def test_consumable_high_revenue_is_high(self):
        findings = audit([{
            "app_name": "puzzle-game",
            "validates_receipt_server_side": False,
            "unlocks_consumable_content": True,
            "monthly_revenue_at_risk": 5000.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_server_validation(self):
        findings = audit([{
            "app_name": "puzzle-game",
            "validates_receipt_server_side": True,
            "unlocks_consumable_content": True,
            "monthly_revenue_at_risk": 5000.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
