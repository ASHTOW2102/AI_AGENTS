import unittest

from agent import audit


class TestWebSocketReconnectStormAudit(unittest.TestCase):
    def test_flags_large_fleet_no_jitter(self):
        findings = audit([{"name": "c1", "reconnects_immediately": True, "has_jitter": False, "fleet_size": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_jitter(self):
        findings = audit([{"name": "c1", "reconnects_immediately": True, "has_jitter": True, "fleet_size": 5000}])
        self.assertEqual(findings, [])

    def test_medium_for_small_fleet_no_jitter(self):
        findings = audit([{"name": "c1", "reconnects_immediately": True, "has_jitter": False, "fleet_size": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
