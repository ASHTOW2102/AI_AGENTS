import unittest
from agent import audit


class CORSWildcardCredentialsAuditTests(unittest.TestCase):

    def test_wildcard_with_credentials(self):
        self.assertTrue(audit({"allow_origin": "*", "allow_credentials": True}))

    def test_ok(self):
        self.assertFalse(audit({"allow_origin": "https://example.com", "allow_credentials": True}))
