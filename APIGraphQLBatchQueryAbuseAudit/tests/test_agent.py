import unittest
from agent import audit


class APIGraphQLBatchQueryAbuseAuditTests(unittest.TestCase):

    def test_unbounded(self):
        self.assertTrue(audit({"allows_batched_operations": True, "batch_size_limit": 0}))

    def test_ok(self):
        self.assertFalse(audit({"allows_batched_operations": True, "batch_size_limit": 10}))
