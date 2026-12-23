import unittest

from agent import audit


class TestDatabaseReplicationFailoverUntestedAudit(unittest.TestCase):
    def test_flags_untested_failover(self):
        findings = audit([{"name": "c1", "automatic_failover_enabled": True, "days_since_last_failover_test": 300, "is_production": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_recently_tested(self):
        findings = audit([{"name": "c1", "automatic_failover_enabled": True, "days_since_last_failover_test": 10, "is_production": True}])
        self.assertEqual(findings, [])

    def test_medium_for_no_failover_configured(self):
        findings = audit([{"name": "c1", "automatic_failover_enabled": False, "days_since_last_failover_test": 10, "is_production": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
