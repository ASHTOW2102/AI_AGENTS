import unittest

from agent import audit


class TestTransactionDeadlockRetryJitterGapAudit(unittest.TestCase):
    def test_flags_high_rate_no_jitter(self):
        findings = audit([{"name": "j1", "deadlock_rate_per_hour": 50, "retries_immediately": True, "has_jitter": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_jitter(self):
        findings = audit([{"name": "j1", "deadlock_rate_per_hour": 50, "retries_immediately": True, "has_jitter": True}])
        self.assertEqual(findings, [])

    def test_medium_for_low_rate_no_jitter(self):
        findings = audit([{"name": "j1", "deadlock_rate_per_hour": 2, "retries_immediately": True, "has_jitter": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_without_immediate_retry(self):
        findings = audit([{"name": "j1", "deadlock_rate_per_hour": 50, "retries_immediately": False, "has_jitter": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
