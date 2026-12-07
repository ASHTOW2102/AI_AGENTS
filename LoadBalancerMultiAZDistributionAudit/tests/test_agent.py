import unittest
from agent import audit


class LoadBalancerMultiAZDistributionAuditTests(unittest.TestCase):

    def test_single_az(self):
        self.assertTrue(audit({"targets_per_az": {"us-east-1a": 5}, "expected_multi_az": True}))

    def test_ok(self):
        self.assertFalse(audit({"targets_per_az": {"us-east-1a": 3, "us-east-1b": 2}, "expected_multi_az": True}))
