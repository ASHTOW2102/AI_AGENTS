import unittest

from agent import audit


class TestBulkImportPartialRowFailureSwallowedAudit(unittest.TestCase):
    def test_flags_marked_successful_with_drops(self):
        findings = audit([{"name": "i1", "failed_rows": 5, "total_rows": 100, "reports_failed_rows_to_user": False, "marked_successful": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_reported(self):
        findings = audit([{"name": "i1", "failed_rows": 5, "total_rows": 100, "reports_failed_rows_to_user": True, "marked_successful": True}])
        self.assertEqual(findings, [])

    def test_medium_for_unreported_moderate_failures(self):
        findings = audit([{"name": "i1", "failed_rows": 5, "total_rows": 100, "reports_failed_rows_to_user": False, "marked_successful": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_zero_failures(self):
        findings = audit([{"name": "i1", "failed_rows": 0, "total_rows": 100, "reports_failed_rows_to_user": False, "marked_successful": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
