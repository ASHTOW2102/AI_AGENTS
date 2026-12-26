import unittest

from agent import audit


class TestBatchJobConcurrencyLimitExceededAudit(unittest.TestCase):
    def test_flags_large_overshoot(self):
        findings = audit([{"name": "j1", "max_concurrent_instances": 100, "downstream_connection_limit": 50, "connections_per_instance": 2}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_limit(self):
        findings = audit([{"name": "j1", "max_concurrent_instances": 10, "downstream_connection_limit": 50, "connections_per_instance": 2}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_overshoot(self):
        findings = audit([{"name": "j1", "max_concurrent_instances": 30, "downstream_connection_limit": 50, "connections_per_instance": 2}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
