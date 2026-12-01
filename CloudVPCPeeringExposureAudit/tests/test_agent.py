import unittest
from agent import audit


class CloudVPCPeeringExposureAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"allows_transitive_routing": True, "peer_network_trust_level": "untrusted"}))

    def test_ok(self):
        self.assertFalse(audit({"allows_transitive_routing": True, "peer_network_trust_level": "trusted"}))
