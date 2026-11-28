import unittest
from agent import audit


class CookieScopeSentryTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_session_cookie": True, "scoped_to_parent_domain": True}))

    def test_ok(self):
        self.assertFalse(audit({"is_session_cookie": True, "scoped_to_parent_domain": False}))
