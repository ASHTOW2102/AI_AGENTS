import unittest
from agent import audit


class GitTagImmutabilityAuditTests(unittest.TestCase):

    def test_unprotected(self):
        self.assertTrue(audit({"tag_protection_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"tag_protection_enabled": True}))
