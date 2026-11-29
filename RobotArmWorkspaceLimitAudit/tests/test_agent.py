import unittest
from agent import audit


class RobotArmWorkspaceLimitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"enforces_joint_limit_software_stop": False}))

    def test_ok(self):
        self.assertFalse(audit({"enforces_joint_limit_software_stop": True}))
