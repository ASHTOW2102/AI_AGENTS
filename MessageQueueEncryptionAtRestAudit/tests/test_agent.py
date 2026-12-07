import unittest
from agent import audit


class MessageQueueEncryptionAtRestAuditTests(unittest.TestCase):

    def test_disabled(self):
        self.assertTrue(audit({"encryption_at_rest_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"encryption_at_rest_enabled": True}))
