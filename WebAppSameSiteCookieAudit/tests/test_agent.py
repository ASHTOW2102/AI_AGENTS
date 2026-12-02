import unittest
from agent import audit


class WebAppSameSiteCookieAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_session_cookie": True, "samesite_attribute": "none"}))

    def test_ok(self):
        self.assertFalse(audit({"is_session_cookie": True, "samesite_attribute": "lax"}))
