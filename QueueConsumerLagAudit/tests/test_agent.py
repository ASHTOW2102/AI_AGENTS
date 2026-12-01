import unittest
from agent import audit


class QueueConsumerLagAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"messages_in_queue": 50000, "max_acceptable_backlog": 1000}))

    def test_ok(self):
        self.assertFalse(audit({"messages_in_queue": 200, "max_acceptable_backlog": 1000}))
