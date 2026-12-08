import unittest
from agent import audit


class MessageQueueRedriveLoopAuditTests(unittest.TestCase):

    def test_loop(self):
        self.assertTrue(audit({"dlq_redrive_target": "queue-a", "original_source_queue": "queue-a"}))

    def test_ok(self):
        self.assertFalse(audit({"dlq_redrive_target": "queue-b", "original_source_queue": "queue-a"}))
