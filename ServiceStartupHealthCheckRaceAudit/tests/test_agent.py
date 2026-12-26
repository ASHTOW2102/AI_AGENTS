import unittest

from agent import audit


class TestServiceStartupHealthCheckRaceAudit(unittest.TestCase):
    def test_flags_no_dependency_check_or_warmup(self):
        findings = audit([{"name": "s1", "health_check_verifies_dependencies": False, "receives_traffic_on_pass": True, "has_cold_dependency_warmup": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_verified(self):
        findings = audit([{"name": "s1", "health_check_verifies_dependencies": True, "receives_traffic_on_pass": True, "has_cold_dependency_warmup": False}])
        self.assertEqual(findings, [])

    def test_medium_with_warmup_fallback(self):
        findings = audit([{"name": "s1", "health_check_verifies_dependencies": False, "receives_traffic_on_pass": True, "has_cold_dependency_warmup": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
