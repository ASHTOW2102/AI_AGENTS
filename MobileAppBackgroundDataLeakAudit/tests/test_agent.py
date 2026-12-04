import unittest
from agent import audit


class MobileAppBackgroundDataLeakAuditTests(unittest.TestCase):

    def test_unmasked(self):
        self.assertTrue(audit({"displays_sensitive_data": True, "masks_view_on_background": False}))

    def test_ok(self):
        self.assertFalse(audit({"displays_sensitive_data": True, "masks_view_on_background": True}))
