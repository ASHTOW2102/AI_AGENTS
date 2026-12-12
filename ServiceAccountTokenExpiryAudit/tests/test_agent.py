import unittest
from agent import audit


class ServiceAccountTokenExpiryAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_until_expiry": 100, "min_safe_days_until_expiry": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_until_expiry": 5, "min_safe_days_until_expiry": 10}))
