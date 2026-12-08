import unittest
from agent import audit


class MobileAppDeepLinkIntentFilterAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"handles_deep_links": True, "auto_verify_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"handles_deep_links": True, "auto_verify_enabled": True}))
