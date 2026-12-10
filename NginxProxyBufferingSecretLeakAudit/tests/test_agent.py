import unittest
from agent import audit


class NginxProxyBufferingSecretLeakAuditTests(unittest.TestCase):

    def test_logs_auth_headers(self):
        self.assertTrue(audit({"logs_upstream_headers": True, "upstream_has_auth_headers": True}))

    def test_ok(self):
        self.assertFalse(audit({"logs_upstream_headers": False}))
