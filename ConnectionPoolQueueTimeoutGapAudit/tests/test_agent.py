import unittest

from agent import audit


class TestConnectionPoolQueueTimeoutGapAudit(unittest.TestCase):
    def test_flags_high_utilization_no_timeout(self):
        findings = audit([{"name": "p1", "max_connections": 100, "peak_in_use": 98, "has_queue_timeout": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_timeout(self):
        findings = audit([{"name": "p1", "max_connections": 100, "peak_in_use": 98, "has_queue_timeout": True}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_utilization(self):
        findings = audit([{"name": "p1", "max_connections": 100, "peak_in_use": 85, "has_queue_timeout": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
