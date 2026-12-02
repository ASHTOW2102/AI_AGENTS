import unittest
from agent import audit


class LoadBalancerHealthCheckGracePeriodAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"health_check_grace_period_s": 10, "app_startup_time_s": 30}))

    def test_ok(self):
        self.assertFalse(audit({"health_check_grace_period_s": 60, "app_startup_time_s": 30}))
