import unittest
from agent import audit


class FeatureFlagStaleFlagAuditTests(unittest.TestCase):

    def test_stale(self):
        self.assertTrue(audit({"rollout_percentage": 100, "days_at_full_rollout": 120, "max_cleanup_grace_days": 30}))

    def test_ok(self):
        self.assertFalse(audit({"rollout_percentage": 100, "days_at_full_rollout": 5, "max_cleanup_grace_days": 30}))
