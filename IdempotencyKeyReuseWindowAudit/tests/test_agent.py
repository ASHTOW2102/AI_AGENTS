import unittest

from agent import audit


class TestIdempotencyKeyReuseWindowAudit(unittest.TestCase):
    def test_flags_missing_window(self):
        findings = audit([{"name": "e1", "idempotency_window_minutes": None, "typical_retry_window_minutes": 10}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_window_covers_retries(self):
        findings = audit([{"name": "e1", "idempotency_window_minutes": 30, "typical_retry_window_minutes": 10}])
        self.assertEqual(findings, [])

    def test_medium_when_window_too_short(self):
        findings = audit([{"name": "e1", "idempotency_window_minutes": 5, "typical_retry_window_minutes": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
