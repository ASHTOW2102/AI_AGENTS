import unittest

from agent import audit


class TestBillingUsageMeteringGapAudit(unittest.TestCase):
    def test_flags_high_volume_gap(self):
        findings = audit([{"name": "e1", "is_billable": True, "always_records_usage": False, "monthly_call_volume": 500000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_always_recorded(self):
        findings = audit([{"name": "e1", "is_billable": True, "always_records_usage": True, "monthly_call_volume": 500000}])
        self.assertEqual(findings, [])

    def test_medium_for_low_volume_gap(self):
        findings = audit([{"name": "e1", "is_billable": True, "always_records_usage": False, "monthly_call_volume": 500}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
