import unittest
from agent import audit


class TokenLeakScoutTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"passes_auth_token_in_url_query_string": True}))

    def test_ok(self):
        self.assertFalse(audit({"passes_auth_token_in_url_query_string": False}))
