import unittest

from agent import audit


class TestDataWarehouseColumnPIITaggingGapAudit(unittest.TestCase):
    def test_flags_queryable_untagged_pii(self):
        findings = audit([{"name": "c1", "looks_like_pii": True, "tagged_as_sensitive": False, "is_queryable_by_analysts": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_tagged(self):
        findings = audit([{"name": "c1", "looks_like_pii": True, "tagged_as_sensitive": True, "is_queryable_by_analysts": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_queryable_untagged(self):
        findings = audit([{"name": "c1", "looks_like_pii": True, "tagged_as_sensitive": False, "is_queryable_by_analysts": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_not_pii(self):
        findings = audit([{"name": "c1", "looks_like_pii": False, "tagged_as_sensitive": False, "is_queryable_by_analysts": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
