import unittest

from agent import audit


class TestRetryAfterHeaderIgnoredAudit(unittest.TestCase):
    def test_flags_ignored_retry_after(self):
        findings = audit([{"name": "c1", "honors_retry_after": False, "retries_on_429": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_honored(self):
        findings = audit([{"name": "c1", "honors_retry_after": True, "retries_on_429": True}])
        self.assertEqual(findings, [])

    def test_no_finding_without_retries(self):
        findings = audit([{"name": "c1", "honors_retry_after": False, "retries_on_429": False, "retries_on_503": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
