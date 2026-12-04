import unittest
from agent import audit


class QueueConsumerIdempotencyAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"idempotency_check_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"idempotency_check_enabled": True}))
