import unittest
from agent import audit


class VPNSplitTunnelDataExfilAuditTests(unittest.TestCase):

    def test_split_tunnel_sensitive(self):
        self.assertTrue(audit({"split_tunnel_enabled": True, "handles_sensitive_data": True}))

    def test_ok(self):
        self.assertFalse(audit({"split_tunnel_enabled": False, "dns_leak_protection": True}))
