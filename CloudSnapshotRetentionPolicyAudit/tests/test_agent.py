import unittest
from agent import audit


class CloudSnapshotRetentionPolicyAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"retention_policy_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"retention_policy_configured": True}))
