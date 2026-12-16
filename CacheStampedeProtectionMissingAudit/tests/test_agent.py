import unittest

from agent import audit


class TestCacheStampedeProtectionMissingAudit(unittest.TestCase):
    def test_flags_high_concurrency_expensive_regen(self):
        findings = audit([{"key": "k1", "concurrent_readers": 100, "has_stampede_protection": False, "regeneration_cost_ms": 500}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_protection(self):
        findings = audit([{"key": "k1", "concurrent_readers": 100, "has_stampede_protection": True, "regeneration_cost_ms": 500}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_concurrency(self):
        findings = audit([{"key": "k1", "concurrent_readers": 25, "has_stampede_protection": False, "regeneration_cost_ms": 50}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
