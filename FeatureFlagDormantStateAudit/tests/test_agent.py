import unittest
from agent import audit


class FeatureFlagDormantStateAuditTests(unittest.TestCase):

    def test_stale(self):
        self.assertTrue(audit({"days_at_current_state": 120, "rollout_percentage": 100}))

    def test_ok(self):
        self.assertFalse(audit({"days_at_current_state": 10, "rollout_percentage": 50}))
