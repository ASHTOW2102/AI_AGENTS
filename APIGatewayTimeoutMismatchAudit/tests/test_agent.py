import unittest

from agent import audit


class TestAPIGatewayTimeoutMismatchAudit(unittest.TestCase):
    def test_flags_gateway_shorter_than_upstream(self):
        findings = audit([{"path": "/r", "gateway_timeout_ms": 5000, "upstream_timeout_ms": 30000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_aligned(self):
        findings = audit([{"path": "/r", "gateway_timeout_ms": 30000, "upstream_timeout_ms": 29000}])
        self.assertEqual(findings, [])

    def test_medium_for_excessive_gap(self):
        findings = audit([{"path": "/r", "gateway_timeout_ms": 60000, "upstream_timeout_ms": 5000}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
