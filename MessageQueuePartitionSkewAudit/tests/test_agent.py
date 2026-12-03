import unittest
from agent import audit


class MessageQueuePartitionSkewAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"partition_message_counts": [100, 5000]}))

    def test_ok(self):
        self.assertFalse(audit({"partition_message_counts": [900, 1000]}))
