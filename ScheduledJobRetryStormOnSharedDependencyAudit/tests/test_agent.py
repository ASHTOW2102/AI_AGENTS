import unittest

from agent import audit


class TestScheduledJobRetryStormOnSharedDependencyAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "shares_dependency_with_many_jobs": True, "retry_backoff_too_short": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "shares_dependency_with_many_jobs": False, "retry_backoff_too_short": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "shares_dependency_with_many_jobs": True, "retry_backoff_too_short": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
