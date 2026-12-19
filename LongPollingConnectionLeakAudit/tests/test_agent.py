import unittest

from agent import audit


class TestLongPollingConnectionLeakAudit(unittest.TestCase):
    def test_flags_high_connection_count_without_timeout(self):
        findings = audit([{"name": "e1", "has_server_timeout": False, "avg_open_connections": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_timeout(self):
        findings = audit([{"name": "e1", "has_server_timeout": True, "avg_open_connections": 5000}])
        self.assertEqual(findings, [])

    def test_medium_for_low_connection_count(self):
        findings = audit([{"name": "e1", "has_server_timeout": False, "avg_open_connections": 50}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
