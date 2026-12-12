import unittest
from agent import audit


class GraphQLBatchingAbuseAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"batched_query_count": 100, "max_batched_queries_per_request": 10}))

    def test_ok(self):
        self.assertFalse(audit({"batched_query_count": 5, "max_batched_queries_per_request": 10}))
