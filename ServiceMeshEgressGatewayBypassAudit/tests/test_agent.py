import unittest
from agent import audit


class ServiceMeshEgressGatewayBypassAuditTests(unittest.TestCase):

    def test_bypassable(self):
        self.assertTrue(audit({"direct_outbound_allowed": True, "egress_gateway_configured": True}))

    def test_ok(self):
        self.assertFalse(audit({"direct_outbound_allowed": False, "egress_gateway_configured": True}))
