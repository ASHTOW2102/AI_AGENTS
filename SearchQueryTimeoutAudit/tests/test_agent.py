import unittest
from agent import audit


class SearchQueryTimeoutAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_query_timeout": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_query_timeout": True}))
