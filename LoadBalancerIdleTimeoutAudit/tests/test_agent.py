import unittest
from agent import audit


class LoadBalancerIdleTimeoutAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"idle_timeout_s": 60, "backend_keep_alive_timeout_s": 60}))

    def test_ok(self):
        self.assertFalse(audit({"idle_timeout_s": 30, "backend_keep_alive_timeout_s": 60}))
