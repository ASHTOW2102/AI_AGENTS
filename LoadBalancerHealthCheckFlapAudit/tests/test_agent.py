import unittest
from agent import audit


class LoadBalancerHealthCheckFlapAuditTests(unittest.TestCase):

    def test_flap_prone(self):
        self.assertTrue(audit({"unhealthy_threshold": 1}))

    def test_ok(self):
        self.assertFalse(audit({"unhealthy_threshold": 3, "interval_seconds": 10, "timeout_seconds": 5}))
