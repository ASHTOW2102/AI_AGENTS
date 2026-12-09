import unittest
from agent import audit


class GraphQLQueryDepthLimitAuditTests(unittest.TestCase):

    def test_no_depth_limit(self):
        self.assertTrue(audit({}))

    def test_ok(self):
        self.assertFalse(audit({"max_query_depth": 10, "max_query_complexity": 1000, "observed_max_complexity": 200}))
