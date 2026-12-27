import unittest

from agent import audit


class TestCustomerInvoiceCurrencyRoundingDriftAudit(unittest.TestCase):
    def test_high_volume_drift_is_high(self):
        findings = audit([{
            "invoice_id": "inv-sub-plan",
            "computed_line_item_total": 19.994,
            "stated_invoice_total": 19.97,
            "currency_smallest_unit": 0.01,
            "is_zero_decimal_currency": False,
            "monthly_invoice_volume": 50000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_smallest_unit(self):
        findings = audit([{
            "invoice_id": "inv-sub-plan",
            "computed_line_item_total": 19.995,
            "stated_invoice_total": 19.99,
            "currency_smallest_unit": 0.01,
            "is_zero_decimal_currency": False,
            "monthly_invoice_volume": 50000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
