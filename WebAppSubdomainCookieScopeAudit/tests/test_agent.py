import unittest
from agent import audit


class WebAppSubdomainCookieScopeAuditTests(unittest.TestCase):

    def test_overscoped(self):
        self.assertTrue(audit({"is_session_cookie": True, "domain": ".example.com"}))

    def test_ok(self):
        self.assertFalse(audit({"is_session_cookie": True, "domain": "app.example.com"}))
