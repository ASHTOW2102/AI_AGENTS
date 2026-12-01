import unittest
from agent import audit


class FeatureFlagTargetingOverlapAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_conflicting_targeting_rules": True}))

    def test_ok(self):
        self.assertFalse(audit({"has_conflicting_targeting_rules": False}))
