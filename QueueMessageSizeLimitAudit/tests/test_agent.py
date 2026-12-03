import unittest
from agent import audit


class QueueMessageSizeLimitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"enforces_max_message_size": False}))

    def test_ok(self):
        self.assertFalse(audit({"enforces_max_message_size": True}))
