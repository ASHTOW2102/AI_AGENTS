import unittest
from agent import audit


class MotionPlannerCollisionMarginAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"planned_clearance_m": 0.02, "min_required_clearance_m": 0.1}))

    def test_ok(self):
        self.assertFalse(audit({"planned_clearance_m": 0.3, "min_required_clearance_m": 0.1}))
