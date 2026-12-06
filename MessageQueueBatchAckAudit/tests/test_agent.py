import unittest
from agent import audit


class MessageQueueBatchAckAuditTests(unittest.TestCase):

    def test_batch_ack(self):
        self.assertTrue(audit({"processes_in_batches": True, "per_message_ack_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"processes_in_batches": True, "per_message_ack_enabled": True}))
