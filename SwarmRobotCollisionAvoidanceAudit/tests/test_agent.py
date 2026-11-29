import unittest
from agent import audit


class SwarmRobotCollisionAvoidanceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"inter_robot_collision_avoidance_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"inter_robot_collision_avoidance_enabled": True}))
