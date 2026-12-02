import unittest
from agent import audit


class MobileAppScreenshotProtectionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"displays_sensitive_data": True, "blocks_screenshots": False}))

    def test_ok(self):
        self.assertFalse(audit({"displays_sensitive_data": True, "blocks_screenshots": True}))
