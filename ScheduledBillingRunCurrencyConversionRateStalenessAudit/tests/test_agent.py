import unittest

from agent import audit


class TestScheduledBillingRunCurrencyConversionRateStalenessAudit(unittest.TestCase):
    def test_volatile_pair_many_invoices_is_high(self):
        findings = audit([{
            "billing_run_id": "run-2026-12-31",
            "exchange_rate_snapshot_age_hours": 72,
            "provider_refresh_interval_hours": 24,
            "affected_invoice_count": 500,
            "currency_pair_volatility": "high",
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fresh(self):
        findings = audit([{
            "billing_run_id": "run-2026-12-31",
            "exchange_rate_snapshot_age_hours": 12,
            "provider_refresh_interval_hours": 24,
            "affected_invoice_count": 500,
            "currency_pair_volatility": "high",
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
