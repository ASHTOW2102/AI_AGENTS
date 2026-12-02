import unittest
from agent import audit


class MessageQueueEncryptionInTransitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"encryption_in_transit_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"encryption_in_transit_enabled": True}))
