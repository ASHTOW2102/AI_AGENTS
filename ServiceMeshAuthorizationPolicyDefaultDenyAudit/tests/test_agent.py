import unittest
from agent import audit


class ServiceMeshAuthorizationPolicyDefaultDenyAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"default_deny_policy_present": False}))

    def test_ok(self):
        self.assertFalse(audit({"default_deny_policy_present": True}))
