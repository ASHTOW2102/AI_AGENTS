import unittest
from agent import audit


class FeatureFlagStickyBucketingAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_percentage_rollout": True, "sticky_bucketing_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_percentage_rollout": True, "sticky_bucketing_enabled": True}))
