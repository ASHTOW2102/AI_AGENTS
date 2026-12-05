import unittest
from agent import audit


class MessageQueuePoisonPillAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"max_receive_count": 0}))

    def test_ok(self):
        self.assertFalse(audit({"max_receive_count": 5}))
