import unittest
from agent import audit


class OAuthRedirectUriWildcardAuditTests(unittest.TestCase):

    def test_wildcard_uri(self):
        self.assertTrue(audit({"redirect_uris": ["https://example.com/*"]}))

    def test_ok(self):
        self.assertFalse(audit({"redirect_uris": ["https://example.com/callback"]}))
