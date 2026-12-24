import unittest

from agent import audit


class TestCheckoutInventoryOversellRaceAudit(unittest.TestCase):
    def test_flags_low_stock_high_concurrency(self):
        findings = audit([{"name": "s1", "reserves_stock_atomically": False, "stock_level": 5, "concurrent_checkout_sessions": 8}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_atomic(self):
        findings = audit([{"name": "s1", "reserves_stock_atomically": True, "stock_level": 5, "concurrent_checkout_sessions": 8}])
        self.assertEqual(findings, [])

    def test_medium_for_low_stock_low_concurrency(self):
        findings = audit([{"name": "s1", "reserves_stock_atomically": False, "stock_level": 5, "concurrent_checkout_sessions": 1}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_stock_plentiful(self):
        findings = audit([{"name": "s1", "reserves_stock_atomically": False, "stock_level": 500, "concurrent_checkout_sessions": 8}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
