import unittest
from agent import audit


class LoadBalancerTargetDeregistrationDelayAuditTests(unittest.TestCase):

    def test_too_short(self):
        self.assertTrue(audit({"deregistration_delay_seconds": 10, "client_request_timeout_seconds": 30}))

    def test_ok(self):
        self.assertFalse(audit({"deregistration_delay_seconds": 60, "client_request_timeout_seconds": 30}))
