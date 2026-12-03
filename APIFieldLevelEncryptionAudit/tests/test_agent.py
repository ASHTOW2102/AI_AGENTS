import unittest
from agent import audit


class APIFieldLevelEncryptionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_pii": True, "field_level_encrypted": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_pii": True, "field_level_encrypted": True}))
