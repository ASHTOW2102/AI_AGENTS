import unittest
from agent import audit


class RobotBatteryThermalAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"temperature_c": 65, "max_safe_temperature_c": 45}))

    def test_ok(self):
        self.assertFalse(audit({"temperature_c": 30, "max_safe_temperature_c": 45}))
