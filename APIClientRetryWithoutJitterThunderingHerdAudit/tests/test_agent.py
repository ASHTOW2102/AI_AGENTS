import unittest

from agent import audit


class TestAPIClientRetryWithoutJitterThunderingHerdAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "retry_without_jitter": True, "fixed_retry_interval_shared_across_fleet": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "retry_without_jitter": False, "fixed_retry_interval_shared_across_fleet": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "retry_without_jitter": True, "fixed_retry_interval_shared_across_fleet": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
