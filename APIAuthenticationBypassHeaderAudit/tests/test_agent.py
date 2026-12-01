import unittest
from agent import audit


class APIAuthenticationBypassHeaderAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"trusts_internal_auth_bypass_header": True, "header_is_stripped_at_edge": False}))

    def test_ok(self):
        self.assertFalse(audit({"trusts_internal_auth_bypass_header": True, "header_is_stripped_at_edge": True}))
