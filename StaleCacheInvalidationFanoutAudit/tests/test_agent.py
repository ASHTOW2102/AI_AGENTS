import unittest

from agent import audit


class TestStaleCacheInvalidationFanoutAudit(unittest.TestCase):
    def test_flags_large_miss_count(self):
        findings = audit([{"name": "i1", "derived_key_count": 10, "keys_invalidated": 1}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fully_invalidated(self):
        findings = audit([{"name": "i1", "derived_key_count": 5, "keys_invalidated": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_small_miss_count(self):
        findings = audit([{"name": "i1", "derived_key_count": 3, "keys_invalidated": 1}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
