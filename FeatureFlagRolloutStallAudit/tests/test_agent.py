import unittest
from agent import audit


class FeatureFlagRolloutStallAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_stalled": 100, "max_days_stalled": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_stalled": 5, "max_days_stalled": 10}))
