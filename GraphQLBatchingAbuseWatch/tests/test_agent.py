import unittest
from agent import audit


class GraphQLBatchingAbuseWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"limits_query_aliases": False}))

    def test_ok(self):
        self.assertFalse(audit({"limits_query_aliases": True}))
