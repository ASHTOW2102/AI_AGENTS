import unittest

from agent import audit


class TestAPIRateLimitHeaderMissingAudit(unittest.TestCase):
    def test_flags_no_headers_at_all(self):
        findings = audit([{"name": "e1", "is_rate_limited": True, "response_headers": []}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_all_headers(self):
        findings = audit([{"name": "e1", "is_rate_limited": True, "response_headers": ["X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"]}])
        self.assertEqual(findings, [])

    def test_medium_for_partial_headers(self):
        findings = audit([{"name": "e1", "is_rate_limited": True, "response_headers": ["X-RateLimit-Limit"]}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
