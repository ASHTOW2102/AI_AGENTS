import unittest
from agent import audit


class CDNCacheKeyQueryStringAuditTests(unittest.TestCase):

    def test_missing_query_key(self):
        self.assertTrue(audit({"cache_by_query_string": False, "responses_vary_by_query": True}))

    def test_ok(self):
        self.assertFalse(audit({"cache_by_query_string": True, "allowed_query_params": ["page"]}))
