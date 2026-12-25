import unittest

from agent import audit


class TestDataPipelineLateArrivingDataSilentDropAudit(unittest.TestCase):
    def test_flags_billing_pipeline_drop(self):
        findings = audit([{"name": "p1", "handles_late_arrivals": False, "late_record_rate_pct": 2, "feeds_billing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_handled(self):
        findings = audit([{"name": "p1", "handles_late_arrivals": True, "late_record_rate_pct": 2, "feeds_billing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_billing_drop(self):
        findings = audit([{"name": "p1", "handles_late_arrivals": False, "late_record_rate_pct": 3, "feeds_billing": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_negligible_rate(self):
        findings = audit([{"name": "p1", "handles_late_arrivals": False, "late_record_rate_pct": 0, "feeds_billing": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
