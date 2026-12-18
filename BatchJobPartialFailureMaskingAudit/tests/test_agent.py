import unittest

from agent import audit


class TestBatchJobPartialFailureMaskingAudit(unittest.TestCase):
    def test_flags_high_failure_ratio(self):
        findings = audit([{"name": "b1", "reports_overall_status_only": True, "failed_item_count": 50, "total_item_count": 100}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_without_masking(self):
        findings = audit([{"name": "b1", "reports_overall_status_only": False, "failed_item_count": 50, "total_item_count": 100}])
        self.assertEqual(findings, [])

    def test_medium_for_low_failure_ratio(self):
        findings = audit([{"name": "b1", "reports_overall_status_only": True, "failed_item_count": 2, "total_item_count": 100}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
