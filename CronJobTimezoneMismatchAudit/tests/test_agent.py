import unittest
from agent import audit


class CronJobTimezoneMismatchAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"timezone_offset_drift_hours": 100, "max_allowed_drift_hours": 10}))

    def test_ok(self):
        self.assertFalse(audit({"timezone_offset_drift_hours": 5, "max_allowed_drift_hours": 10}))
