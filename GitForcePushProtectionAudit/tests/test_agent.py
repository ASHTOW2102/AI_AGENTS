import unittest
from agent import audit


class GitForcePushProtectionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_shared_feature_branch": True, "allows_force_push": True}))

    def test_ok(self):
        self.assertFalse(audit({"is_shared_feature_branch": True, "allows_force_push": False}))
