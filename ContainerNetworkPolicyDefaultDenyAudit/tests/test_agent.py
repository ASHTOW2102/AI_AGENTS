import unittest
from agent import audit


class ContainerNetworkPolicyDefaultDenyAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_default_deny_network_policy": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_default_deny_network_policy": True}))
