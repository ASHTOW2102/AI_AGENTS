import unittest
from agent import audit


class ActuatorDutyCycleAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"duty_cycle_percentage": 90, "max_rated_duty_cycle_percentage": 60}))

    def test_ok(self):
        self.assertFalse(audit({"duty_cycle_percentage": 40, "max_rated_duty_cycle_percentage": 60}))
