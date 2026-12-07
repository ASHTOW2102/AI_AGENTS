import unittest
from agent import audit


class OAuthRefreshTokenReuseDetectionAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"rotates_refresh_tokens": True, "reuse_detection_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"rotates_refresh_tokens": True, "reuse_detection_enabled": True}))
