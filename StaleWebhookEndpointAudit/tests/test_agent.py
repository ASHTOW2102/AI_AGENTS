import unittest

from agent import audit


class TestStaleWebhookEndpointAudit(unittest.TestCase):
    def test_flags_high_consecutive_failures(self):
        findings = audit([{"url": "https://x", "consecutive_failures": 80, "auto_deactivated": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_deactivated(self):
        findings = audit([{"url": "https://x", "consecutive_failures": 80, "auto_deactivated": True}])
        self.assertEqual(findings, [])

    def test_medium_for_stale_success(self):
        findings = audit([{"url": "https://x", "consecutive_failures": 1, "auto_deactivated": False, "last_success_days_ago": 20}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
