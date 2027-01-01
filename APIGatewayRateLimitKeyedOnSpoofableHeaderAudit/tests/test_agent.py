import unittest

from agent import audit


class TestAPIGatewayRateLimitKeyedOnSpoofableHeaderAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "rate_limit_keyed_on_client_header": True, "header_not_verified_by_gateway": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "rate_limit_keyed_on_client_header": False, "header_not_verified_by_gateway": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "rate_limit_keyed_on_client_header": True, "header_not_verified_by_gateway": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
