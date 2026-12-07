import unittest
from agent import audit


class WebAppUpgradeInsecureRequestsAuditTests(unittest.TestCase):

    def test_mixed(self):
        self.assertTrue(audit({"served_over_https": True, "has_http_subresources": True, "upgrade_insecure_requests_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"served_over_https": True, "has_http_subresources": True, "upgrade_insecure_requests_enabled": True}))
