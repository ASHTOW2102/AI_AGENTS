import unittest

from agent import audit


class TestCacheInvalidationFanoutMissingDependentKeyAudit(unittest.TestCase):
    def test_flags_frequent_writes_without_fanout(self):
        findings = audit([{"name": "e1", "dependent_cache_keys": ["k1"], "invalidates_dependents_on_write": False, "is_frequently_written": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_invalidated(self):
        findings = audit([{"name": "e1", "dependent_cache_keys": ["k1"], "invalidates_dependents_on_write": True, "is_frequently_written": True}])
        self.assertEqual(findings, [])

    def test_medium_for_infrequent_writes_without_fanout(self):
        findings = audit([{"name": "e1", "dependent_cache_keys": ["k1"], "invalidates_dependents_on_write": False, "is_frequently_written": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_without_dependent_keys(self):
        findings = audit([{"name": "e1", "dependent_cache_keys": [], "invalidates_dependents_on_write": False, "is_frequently_written": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
