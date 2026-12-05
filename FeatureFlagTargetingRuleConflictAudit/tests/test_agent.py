import unittest
from agent import audit


class FeatureFlagTargetingRuleConflictAuditTests(unittest.TestCase):

    def test_conflict(self):
        self.assertTrue(audit({"has_overlapping_targeting_rules": True, "rule_priority_defined": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_overlapping_targeting_rules": True, "rule_priority_defined": True}))
