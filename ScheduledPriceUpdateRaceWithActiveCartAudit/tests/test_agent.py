import unittest

from agent import audit


class TestScheduledPriceUpdateRaceWithActiveCartAudit(unittest.TestCase):
    def test_large_increase_many_carts_is_high(self):
        findings = audit([{
            "product_id": "sku-4471",
            "reconciles_active_carts_on_update": False,
            "active_carts_holding_old_price": 80,
            "price_change_percent": 35.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_reconciled(self):
        findings = audit([{
            "product_id": "sku-4471",
            "reconciles_active_carts_on_update": True,
            "active_carts_holding_old_price": 80,
            "price_change_percent": 35.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
