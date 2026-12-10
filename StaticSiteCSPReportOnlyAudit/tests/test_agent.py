import unittest
from agent import audit


class StaticSiteCSPReportOnlyAuditTests(unittest.TestCase):

    def test_long_report_only(self):
        self.assertTrue(audit({"csp_report_only": True, "days_in_report_only": 90}))

    def test_ok(self):
        self.assertFalse(audit({"csp_configured": True, "csp_report_only": False}))
