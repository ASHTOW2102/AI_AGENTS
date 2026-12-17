import unittest

from agent import audit


class TestDatabaseMigrationLockWaitAudit(unittest.TestCase):
    def test_flags_peak_hour_lock(self):
        findings = audit([{"name": "m1", "estimated_lock_seconds": 10, "scheduled_during_peak": True, "uses_online_schema_change": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_online_schema_change(self):
        findings = audit([{"name": "m1", "estimated_lock_seconds": 30, "scheduled_during_peak": True, "uses_online_schema_change": True}])
        self.assertEqual(findings, [])

    def test_medium_for_off_peak_lock(self):
        findings = audit([{"name": "m1", "estimated_lock_seconds": 10, "scheduled_during_peak": False, "uses_online_schema_change": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
