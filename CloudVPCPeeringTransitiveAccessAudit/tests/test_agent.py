import unittest
from agent import audit


class CloudVPCPeeringTransitiveAccessAuditTests(unittest.TestCase):

    def test_transitive(self):
        self.assertTrue(audit({"relies_on_transitive_routing": True}))

    def test_ok(self):
        self.assertFalse(audit({"relies_on_transitive_routing": False}))
