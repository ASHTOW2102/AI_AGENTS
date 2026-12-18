import unittest

from agent import audit


class TestBulkExportRateAnomalyAudit(unittest.TestCase):
    def test_flags_large_spike(self):
        findings = audit([{"account": "a1", "exported_records": 5000, "baseline_avg_records": 100}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_normal_export(self):
        findings = audit([{"account": "a1", "exported_records": 120, "baseline_avg_records": 100}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_spike(self):
        findings = audit([{"account": "a1", "exported_records": 400, "baseline_avg_records": 100}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
