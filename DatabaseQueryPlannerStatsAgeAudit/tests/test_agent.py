import unittest
from agent import audit


class DatabaseQueryPlannerStatsAgeAuditTests(unittest.TestCase):

    def test_stale(self):
        self.assertTrue(audit({"stats_age_hours": 200, "max_stats_age_hours": 24}))

    def test_ok(self):
        self.assertFalse(audit({"stats_age_hours": 2, "max_stats_age_hours": 24}))
