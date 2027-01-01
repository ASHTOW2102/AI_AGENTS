import unittest

from agent import audit


class TestDatabaseQueryPlanRegressionAfterStatsStaleAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "table_stats_stale": True, "query_runs_on_hot_path": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "table_stats_stale": False, "query_runs_on_hot_path": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "table_stats_stale": True, "query_runs_on_hot_path": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
