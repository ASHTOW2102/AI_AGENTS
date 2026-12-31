import unittest

from agent import audit


class TestScheduledInventorySyncOversoldThresholdRaceAudit(unittest.TestCase):
    def test_slow_sync_high_velocity_low_stock_is_high(self):
        findings = audit([{
            "product_sku": "sku-limited-drop",
            "sync_interval_seconds": 30,
            "peak_checkouts_per_second": 2.0,
            "remaining_stock_units": 40,
            "uses_atomic_decrement_at_checkout": False,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_atomic_decrement(self):
        findings = audit([{
            "product_sku": "sku-limited-drop",
            "sync_interval_seconds": 30,
            "peak_checkouts_per_second": 2.0,
            "remaining_stock_units": 40,
            "uses_atomic_decrement_at_checkout": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
