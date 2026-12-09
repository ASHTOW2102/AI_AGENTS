import unittest
from agent import audit


class CertificatePinningStalenessAuditTests(unittest.TestCase):

    def test_expiring_soon(self):
        self.assertTrue(audit({"days_until_pin_expiry": 5}))

    def test_ok(self):
        self.assertFalse(audit({"days_until_pin_expiry": 200, "backup_pin_configured": True}))
