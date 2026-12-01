import unittest
from agent import audit


class WebAppPermissionsPolicyAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_sensitive_browser_apis": True, "permissions_policy_header_present": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_sensitive_browser_apis": True, "permissions_policy_header_present": True}))
