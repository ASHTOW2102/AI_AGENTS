import unittest

from agent import audit


class TestScheduledExportJobTimezoneBoundaryAudit(unittest.TestCase):
    def test_flags_financial_mismatch(self):
        findings = audit([{"name": "e1", "boundary_timezone": "UTC", "business_timezone": "America/New_York", "feeds_financial_reporting": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_aligned(self):
        findings = audit([{"name": "e1", "boundary_timezone": "America/New_York", "business_timezone": "America/New_York", "feeds_financial_reporting": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonfinancial_mismatch(self):
        findings = audit([{"name": "e1", "boundary_timezone": "UTC", "business_timezone": "Europe/London", "feeds_financial_reporting": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
