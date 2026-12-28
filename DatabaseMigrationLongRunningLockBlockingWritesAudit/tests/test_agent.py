import unittest

from agent import audit


class TestDatabaseMigrationLongRunningLockBlockingWritesAudit(unittest.TestCase):
    def test_high_traffic_overrun_is_high(self):
        findings = audit([{
            "migration_name": "add_index_orders_status",
            "takes_exclusive_table_lock": True,
            "estimated_lock_duration_seconds": 90,
            "app_write_timeout_seconds": 30,
            "table_is_high_traffic": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_timeout_budget(self):
        findings = audit([{
            "migration_name": "add_index_orders_status",
            "takes_exclusive_table_lock": True,
            "estimated_lock_duration_seconds": 15,
            "app_write_timeout_seconds": 30,
            "table_is_high_traffic": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
