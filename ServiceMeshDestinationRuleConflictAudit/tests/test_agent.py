import unittest
from agent import audit


class ServiceMeshDestinationRuleConflictAuditTests(unittest.TestCase):

    def test_conflict(self):
        self.assertTrue(audit({"duplicate_host_rule_count": 2}))

    def test_ok(self):
        self.assertFalse(audit({"duplicate_host_rule_count": 1}))
