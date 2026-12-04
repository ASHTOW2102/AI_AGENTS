import unittest
from agent import audit


class MobileAppScreenshotRedactionAuditTests(unittest.TestCase):

    def test_unredacted(self):
        self.assertTrue(audit({"displays_sensitive_data": True, "screenshot_redaction_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"displays_sensitive_data": True, "screenshot_redaction_enabled": True}))
