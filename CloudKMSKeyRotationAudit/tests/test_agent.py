import unittest
from agent import audit


class CloudKMSKeyRotationAuditTests(unittest.TestCase):

    def test_disabled(self):
        self.assertTrue(audit({"is_customer_managed": True, "automatic_rotation_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_customer_managed": True, "automatic_rotation_enabled": True}))
