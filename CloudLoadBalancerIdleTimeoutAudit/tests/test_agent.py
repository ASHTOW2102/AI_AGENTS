import unittest
from agent import audit


class CloudLoadBalancerIdleTimeoutAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"idle_timeout_seconds": 30, "backend_keepalive_timeout_seconds": 60}))

    def test_ok(self):
        self.assertFalse(audit({"idle_timeout_seconds": 90, "backend_keepalive_timeout_seconds": 60}))
