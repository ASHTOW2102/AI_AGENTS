import unittest

from agent import audit


class TestDatabaseReadReplicaStaleReadAfterWriteAudit(unittest.TestCase):
    def test_high_lag_user_visible_is_high(self):
        findings = audit([{
            "flow_name": "update-profile-then-show",
            "reads_from_replica_immediately_after_write": True,
            "typical_replication_lag_ms": 800,
            "uses_read_your_writes_routing": False,
            "result_is_user_visible": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_read_your_writes(self):
        findings = audit([{
            "flow_name": "update-profile-then-show",
            "reads_from_replica_immediately_after_write": True,
            "typical_replication_lag_ms": 800,
            "uses_read_your_writes_routing": True,
            "result_is_user_visible": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
