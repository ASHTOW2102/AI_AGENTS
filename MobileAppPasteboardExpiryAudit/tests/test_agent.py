import unittest
from agent import audit


class MobileAppPasteboardExpiryAuditTests(unittest.TestCase):

    def test_no_expiry(self):
        self.assertTrue(audit({"contains_sensitive_data": True, "expires_after_seconds": 0}))

    def test_ok(self):
        self.assertFalse(audit({"contains_sensitive_data": True, "expires_after_seconds": 30}))
