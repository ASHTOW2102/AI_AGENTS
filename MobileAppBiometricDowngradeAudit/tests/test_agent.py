import unittest
from agent import audit


class MobileAppBiometricDowngradeAuditTests(unittest.TestCase):

    def test_silent_downgrade(self):
        self.assertTrue(audit({"biometric_fallback_enabled": True, "notifies_user_on_downgrade": False}))

    def test_ok(self):
        self.assertFalse(audit({"biometric_fallback_enabled": True, "notifies_user_on_downgrade": True}))
