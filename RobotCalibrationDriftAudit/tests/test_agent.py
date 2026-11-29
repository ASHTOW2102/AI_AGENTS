import unittest
from agent import audit


class RobotCalibrationDriftAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"days_since_last_calibration": 200, "max_calibration_interval_days": 90}))

    def test_ok(self):
        self.assertFalse(audit({"days_since_last_calibration": 30, "max_calibration_interval_days": 90}))
