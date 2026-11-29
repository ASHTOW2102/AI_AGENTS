import unittest
from agent import audit


class RobotEmergencyStopAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_hardware_estop": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_hardware_estop": True, "estop_response_time_ms": 20, "max_allowed_response_ms": 50}))
