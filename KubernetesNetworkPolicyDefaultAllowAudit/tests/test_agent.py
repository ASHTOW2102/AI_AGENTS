import unittest
from agent import audit


class KubernetesNetworkPolicyDefaultAllowAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"default_deny_network_policy_present": False}))

    def test_ok(self):
        self.assertFalse(audit({"default_deny_network_policy_present": True}))
