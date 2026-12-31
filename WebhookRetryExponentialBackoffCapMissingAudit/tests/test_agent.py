import unittest

from agent import audit


class TestWebhookRetryExponentialBackoffCapMissingAudit(unittest.TestCase):
    def test_many_attempts_critical_is_high(self):
        findings = audit([{
            "webhook_name": "order-status-webhook",
            "uses_exponential_backoff": True,
            "has_max_delay_cap": False,
            "max_retry_attempts": 15,
            "is_critical_integration": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_cap(self):
        findings = audit([{
            "webhook_name": "order-status-webhook",
            "uses_exponential_backoff": True,
            "has_max_delay_cap": True,
            "max_retry_attempts": 15,
            "is_critical_integration": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
