import unittest
from agent import audit


class CloudCostReservedInstanceCoverageAuditTests(unittest.TestCase):

    def test_low_coverage(self):
        self.assertTrue(audit({"on_demand_spend_ratio": 0.8, "max_acceptable_on_demand_ratio": 0.3}))

    def test_ok(self):
        self.assertFalse(audit({"on_demand_spend_ratio": 0.1, "max_acceptable_on_demand_ratio": 0.3}))
