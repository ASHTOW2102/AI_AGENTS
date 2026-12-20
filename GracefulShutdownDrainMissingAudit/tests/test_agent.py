import unittest

from agent import audit


class TestGracefulShutdownDrainMissingAudit(unittest.TestCase):
    def test_flags_frequent_deploys_without_draining(self):
        findings = audit([{"name": "s1", "drains_in_flight_requests": False, "deploy_frequency_per_day": 10}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_draining(self):
        findings = audit([{"name": "s1", "drains_in_flight_requests": True, "deploy_frequency_per_day": 10}])
        self.assertEqual(findings, [])

    def test_medium_for_slow_requests_without_draining(self):
        findings = audit([{"name": "s1", "drains_in_flight_requests": False, "deploy_frequency_per_day": 1, "avg_request_duration_ms": 800}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
