import unittest

from agent import audit


class TestStaleFeatureUsageAnalyticsAudit(unittest.TestCase):
    def test_flags_costly_unused_feature(self):
        findings = audit([{"name": "f1", "monthly_active_users": 2, "months_tracked": 8, "maintenance_cost_hours_per_month": 10}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_used_feature(self):
        findings = audit([{"name": "f1", "monthly_active_users": 500, "months_tracked": 8}])
        self.assertEqual(findings, [])

    def test_low_for_unused_low_cost_feature(self):
        findings = audit([{"name": "f1", "monthly_active_users": 1, "months_tracked": 7, "maintenance_cost_hours_per_month": 1}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
