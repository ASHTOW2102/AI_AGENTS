import unittest
from agent import audit


class CloudCostIdleResourceAuditTests(unittest.TestCase):

    def test_idle(self):
        self.assertTrue(audit({"average_utilization_percentage": 1, "idle_threshold_percentage": 5, "days_below_threshold": 30, "grace_period_days": 7}))

    def test_ok(self):
        self.assertFalse(audit({"average_utilization_percentage": 60, "idle_threshold_percentage": 5, "days_below_threshold": 30, "grace_period_days": 7}))
