import unittest
from agent import audit


class LoadBalancerSSLCertExpiryAuditTests(unittest.TestCase):

    def test_expiring(self):
        self.assertTrue(audit({"days_until_expiry": 5, "warning_window_days": 30}))

    def test_ok(self):
        self.assertFalse(audit({"days_until_expiry": 200, "warning_window_days": 30}))
