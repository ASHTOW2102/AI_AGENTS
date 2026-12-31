import unittest

from agent import audit


class TestInternalMetricsDashboardPercentileAggregationAcrossHostsAudit(unittest.TestCase):
    def test_slo_reporting_many_hosts_is_high(self):
        findings = audit([{
            "dashboard_name": "api-latency-overview",
            "averages_per_host_percentiles": True,
            "used_for_slo_reporting": True,
            "host_count": 50,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_averaging_percentiles(self):
        findings = audit([{
            "dashboard_name": "api-latency-overview",
            "averages_per_host_percentiles": False,
            "used_for_slo_reporting": True,
            "host_count": 50,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
