import unittest

from agent import audit


class TestAPIRateLimitQuotaResetBoundaryBurstAudit(unittest.TestCase):
    def test_observed_burst_expensive_resource_is_high(self):
        findings = audit([{
            "limiter_name": "search-endpoint-limiter",
            "uses_fixed_window_algorithm": True,
            "quota_per_window": 100,
            "protects_expensive_resource": True,
            "observed_boundary_straddling_bursts": 7,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sliding_window(self):
        findings = audit([{
            "limiter_name": "search-endpoint-limiter",
            "uses_fixed_window_algorithm": False,
            "quota_per_window": 100,
            "protects_expensive_resource": True,
            "observed_boundary_straddling_bursts": 7,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
