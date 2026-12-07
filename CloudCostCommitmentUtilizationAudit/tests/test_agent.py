import unittest
from agent import audit


class CloudCostCommitmentUtilizationAuditTests(unittest.TestCase):

    def test_underutilized(self):
        self.assertTrue(audit({"utilization_ratio": 0.4, "min_acceptable_utilization_ratio": 0.8}))

    def test_ok(self):
        self.assertFalse(audit({"utilization_ratio": 0.95, "min_acceptable_utilization_ratio": 0.8}))
