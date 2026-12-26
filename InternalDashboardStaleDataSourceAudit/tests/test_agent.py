import unittest

from agent import audit


class TestInternalDashboardStaleDataSourceAudit(unittest.TestCase):
    def test_flags_decision_dashboard(self):
        findings = audit([{"name": "d1", "data_source_is_deprecated": True, "views_last_30_days": 50, "used_for_decisions": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_current(self):
        findings = audit([{"name": "d1", "data_source_is_deprecated": False, "views_last_30_days": 50, "used_for_decisions": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nondecision_dashboard(self):
        findings = audit([{"name": "d1", "data_source_is_deprecated": True, "views_last_30_days": 50, "used_for_decisions": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_unused(self):
        findings = audit([{"name": "d1", "data_source_is_deprecated": True, "views_last_30_days": 0, "used_for_decisions": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
