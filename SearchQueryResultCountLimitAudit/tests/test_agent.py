import unittest
from agent import audit


class SearchQueryResultCountLimitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"enforces_max_result_count": False}))

    def test_ok(self):
        self.assertFalse(audit({"enforces_max_result_count": True}))
