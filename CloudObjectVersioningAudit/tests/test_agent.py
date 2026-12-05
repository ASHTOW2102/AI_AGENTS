import unittest
from agent import audit


class CloudObjectVersioningAuditTests(unittest.TestCase):

    def test_disabled(self):
        self.assertTrue(audit({"holds_critical_data": True, "versioning_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"holds_critical_data": True, "versioning_enabled": True}))
