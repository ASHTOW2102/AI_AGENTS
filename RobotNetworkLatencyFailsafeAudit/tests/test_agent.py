import unittest
from agent import audit


class RobotNetworkLatencyFailsafeAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_failsafe_on_link_loss": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_failsafe_on_link_loss": True, "control_link_latency_ms": 20, "max_acceptable_latency_ms": 100}))
