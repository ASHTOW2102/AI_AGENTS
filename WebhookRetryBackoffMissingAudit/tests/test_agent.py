import unittest

from agent import audit


class TestWebhookRetryBackoffMissingAudit(unittest.TestCase):
    def test_flags_high_retry_count_without_backoff(self):
        findings = audit([{"name": "w1", "retries_on_failure": True, "has_exponential_backoff": False, "max_retries": 5}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_backoff(self):
        findings = audit([{"name": "w1", "retries_on_failure": True, "has_exponential_backoff": True, "max_retries": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_low_retry_count(self):
        findings = audit([{"name": "w1", "retries_on_failure": True, "has_exponential_backoff": False, "max_retries": 2}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
