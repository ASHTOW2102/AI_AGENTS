import unittest
from agent import audit


class PathPlannerDynamicObstacleAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"replans_on_dynamic_obstacle": False}))

    def test_ok(self):
        self.assertFalse(audit({"replans_on_dynamic_obstacle": True}))
