import unittest

from agent import audit


class TestAPIPaginationInconsistentOrderingAudit(unittest.TestCase):
    def test_flags_nonunique_key_with_concurrent_writes(self):
        findings = audit([{"path": "/items", "sort_key_is_unique": False, "allows_concurrent_writes_during_paging": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_unique_key(self):
        findings = audit([{"path": "/items", "sort_key_is_unique": True, "allows_concurrent_writes_during_paging": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonunique_key_no_writes(self):
        findings = audit([{"path": "/items", "sort_key_is_unique": False, "allows_concurrent_writes_during_paging": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
