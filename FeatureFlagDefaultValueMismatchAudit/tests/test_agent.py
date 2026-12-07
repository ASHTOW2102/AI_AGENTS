import unittest
from agent import audit


class FeatureFlagDefaultValueMismatchAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"client_fallback_default": True, "configured_off_value": False}))

    def test_ok(self):
        self.assertFalse(audit({"client_fallback_default": False, "configured_off_value": False}))
