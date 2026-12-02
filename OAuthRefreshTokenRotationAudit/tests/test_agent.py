import unittest
from agent import audit


class OAuthRefreshTokenRotationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_refresh_tokens": True, "rotates_refresh_token_on_use": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_refresh_tokens": True, "rotates_refresh_token_on_use": True}))
