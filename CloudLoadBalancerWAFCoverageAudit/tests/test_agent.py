import unittest
from agent import audit


class CloudLoadBalancerWAFCoverageAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_internet_facing": True, "waf_attached": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_internet_facing": True, "waf_attached": True}))
