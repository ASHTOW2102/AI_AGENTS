import unittest
from agent import audit


class WebAppReportingAPIEndpointAuditTests(unittest.TestCase):

    def test_unlimited(self):
        self.assertTrue(audit({"publicly_reachable": True, "rate_limited": False}))

    def test_ok(self):
        self.assertFalse(audit({"publicly_reachable": True, "rate_limited": True}))
