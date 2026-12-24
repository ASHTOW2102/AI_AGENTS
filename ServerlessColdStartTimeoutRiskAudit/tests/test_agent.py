import unittest

from agent import audit


class TestServerlessColdStartTimeoutRiskAudit(unittest.TestCase):
    def test_flags_large_cold_start_share(self):
        findings = audit([{"name": "f1", "cold_start_ms": 3000, "caller_timeout_ms": 5000, "has_provisioned_concurrency": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_provisioned_concurrency(self):
        findings = audit([{"name": "f1", "cold_start_ms": 3000, "caller_timeout_ms": 5000, "has_provisioned_concurrency": True}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_share(self):
        findings = audit([{"name": "f1", "cold_start_ms": 1500, "caller_timeout_ms": 5000, "has_provisioned_concurrency": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_small_share(self):
        findings = audit([{"name": "f1", "cold_start_ms": 200, "caller_timeout_ms": 5000, "has_provisioned_concurrency": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
