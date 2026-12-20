import unittest

from agent import audit


class TestLoadBalancerHealthCheckFalsePositiveAudit(unittest.TestCase):
    def test_flags_multiple_ignored_dependencies(self):
        findings = audit([{"name": "h1", "checks_downstream_dependencies": False, "critical_dependency_count": 3}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_checked(self):
        findings = audit([{"name": "h1", "checks_downstream_dependencies": True, "critical_dependency_count": 3}])
        self.assertEqual(findings, [])

    def test_medium_for_single_dependency(self):
        findings = audit([{"name": "h1", "checks_downstream_dependencies": False, "critical_dependency_count": 1}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
