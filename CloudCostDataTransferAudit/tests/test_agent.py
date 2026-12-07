import unittest
from agent import audit


class CloudCostDataTransferAuditTests(unittest.TestCase):

    def test_excessive(self):
        self.assertTrue(audit({"monthly_cost_usd": 5000, "cost_alert_threshold_usd": 1000}))

    def test_ok(self):
        self.assertFalse(audit({"monthly_cost_usd": 100, "cost_alert_threshold_usd": 1000}))
