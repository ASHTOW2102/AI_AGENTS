import unittest
from agent import audit


class OAuthPKCEMissingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"is_public_client": True, "pkce_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_public_client": True, "pkce_enabled": True}))
