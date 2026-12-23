import unittest

from agent import audit


class TestKubernetesResourceLimitMissingAudit(unittest.TestCase):
    def test_flags_missing_memory_limit(self):
        findings = audit([{"name": "w1", "has_memory_limit": False, "is_production": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_limits(self):
        findings = audit([{"name": "w1", "has_memory_limit": True, "has_cpu_limit": True, "is_production": True}])
        self.assertEqual(findings, [])

    def test_medium_for_missing_cpu_limit(self):
        findings = audit([{"name": "w1", "has_memory_limit": True, "has_cpu_limit": False, "is_production": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_outside_production(self):
        findings = audit([{"name": "w1", "has_memory_limit": False, "has_cpu_limit": False, "is_production": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
