import unittest
from agent import audit


class RobotJointTorqueLimitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"commanded_torque_nm": 80, "max_rated_torque_nm": 50}))

    def test_ok(self):
        self.assertFalse(audit({"commanded_torque_nm": 30, "max_rated_torque_nm": 50}))
