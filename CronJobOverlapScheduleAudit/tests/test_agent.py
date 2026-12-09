import unittest
from agent import audit


class CronJobOverlapScheduleAuditTests(unittest.TestCase):

    def test_overlap(self):
        self.assertTrue(audit({"interval_seconds": 60, "expected_duration_seconds": 90}))

    def test_ok(self):
        self.assertFalse(audit({"interval_seconds": 60, "expected_duration_seconds": 10, "overlap_protection": True}))
