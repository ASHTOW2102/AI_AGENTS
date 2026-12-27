import unittest

from agent import audit


class TestRateLimitHeaderClientBackoffIgnoredAudit(unittest.TestCase):
    def test_fast_retry_high_volume_is_high(self):
        findings = audit([{
            "client_name": "recommendation-worker",
            "received_429_recently": True,
            "honors_retry_after_header": False,
            "actual_retry_interval_ms": 100,
            "server_retry_after_ms": 5000,
            "daily_request_volume": 50000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_honored(self):
        findings = audit([{
            "client_name": "recommendation-worker",
            "received_429_recently": True,
            "honors_retry_after_header": True,
            "actual_retry_interval_ms": 100,
            "server_retry_after_ms": 5000,
            "daily_request_volume": 50000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
