import unittest
from agent import audit


class MessageQueuePrefetchOverrunAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"prefetch_count": 100, "max_safe_prefetch_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"prefetch_count": 5, "max_safe_prefetch_count": 10}))
