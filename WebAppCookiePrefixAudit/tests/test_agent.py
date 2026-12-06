import unittest
from agent import audit


class WebAppCookiePrefixAuditTests(unittest.TestCase):

    def test_missing_prefix(self):
        self.assertTrue(audit({"name": "session", "is_security_sensitive": True}))

    def test_ok(self):
        self.assertFalse(audit({"name": "__Host-session", "is_security_sensitive": True}))
