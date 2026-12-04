import unittest
from agent import audit


class MobileAppCertificatePinningAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"certificate_pinning_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"certificate_pinning_enabled": True}))
