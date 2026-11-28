import unittest
from agent import audit


class CORSWildcardGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"allow_origin": "*", "allow_credentials": True}))

    def test_ok(self):
        self.assertFalse(audit({"allow_origin": "https://app.example.com", "allow_credentials": True}))
