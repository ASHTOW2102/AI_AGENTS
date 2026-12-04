import unittest
from agent import audit


class LoadBalancerHealthCheckIntervalAuditTests(unittest.TestCase):

    def test_slow_detection(self):
        self.assertTrue(audit({"interval_seconds": 30, "unhealthy_threshold": 5, "max_acceptable_detection_seconds": 60}))

    def test_ok(self):
        self.assertFalse(audit({"interval_seconds": 5, "unhealthy_threshold": 2, "max_acceptable_detection_seconds": 60}))
