import unittest
from agent import audit


class DatabaseReplicaStalenessAuditTests(unittest.TestCase):

    def test_high_lag(self):
        self.assertTrue(audit({"replication_lag_ms": 5000, "max_acceptable_lag_ms": 1000}))

    def test_ok(self):
        self.assertFalse(audit({"replication_lag_ms": 50, "max_acceptable_lag_ms": 1000, "serves_reads": True, "lag_monitoring_enabled": True}))
