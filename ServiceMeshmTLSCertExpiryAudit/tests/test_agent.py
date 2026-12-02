import unittest
from agent import audit


class ServiceMeshmTLSCertExpiryAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"days_until_expiry": 3, "min_warning_days": 14}))

    def test_ok(self):
        self.assertFalse(audit({"days_until_expiry": 60, "min_warning_days": 14}))
