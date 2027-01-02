import unittest

from agent import audit


class TestServiceHealthCheckAlwaysReturnsHealthyAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "health_check_ignores_dependency_status": True, "used_by_load_balancer_for_routing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "health_check_ignores_dependency_status": False, "used_by_load_balancer_for_routing": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "health_check_ignores_dependency_status": True, "used_by_load_balancer_for_routing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
