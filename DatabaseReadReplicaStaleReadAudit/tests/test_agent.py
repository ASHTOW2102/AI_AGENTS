import unittest

from agent import audit


class TestDatabaseReadReplicaStaleReadAudit(unittest.TestCase):
    def test_flags_far_exceeding_lag(self):
        findings = audit([{"name": "r1", "replica_lag_ms": 5000, "max_staleness_tolerated_ms": 1000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_tolerance(self):
        findings = audit([{"name": "r1", "replica_lag_ms": 500, "max_staleness_tolerated_ms": 1000}])
        self.assertEqual(findings, [])

    def test_medium_mildly_exceeding(self):
        findings = audit([{"name": "r1", "replica_lag_ms": 1500, "max_staleness_tolerated_ms": 1000}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
