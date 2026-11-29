import unittest
from agent import audit


class RobotPowerBudgetAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"total_peak_draw_w": 500, "power_supply_rated_w": 350}))

    def test_ok(self):
        self.assertFalse(audit({"total_peak_draw_w": 200, "power_supply_rated_w": 350}))
