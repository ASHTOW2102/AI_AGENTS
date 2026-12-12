import unittest
from agent import audit


class OAuthScopeOverreachAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"granted_scope_count": 100, "max_expected_scope_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"granted_scope_count": 5, "max_expected_scope_count": 10}))
