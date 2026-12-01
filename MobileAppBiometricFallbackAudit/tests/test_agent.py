import unittest
from agent import audit


class MobileAppBiometricFallbackAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_biometric_auth": True, "fallback_to_weak_pin": True}))

    def test_ok(self):
        self.assertFalse(audit({"uses_biometric_auth": True, "fallback_to_weak_pin": False}))
