import unittest
from agent import audit


class VPCFlowLogRetentionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"retention_days": 100, "min_required_retention_days": 10}))

    def test_ok(self):
        self.assertFalse(audit({"retention_days": 5, "min_required_retention_days": 10}))
