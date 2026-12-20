import unittest

from agent import audit


class TestForeignKeyColumnIndexGapAudit(unittest.TestCase):
    def test_flags_large_table_without_index(self):
        findings = audit([{"column": "order_id", "has_index": False, "parent_table_row_estimate": 5_000_000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_index(self):
        findings = audit([{"column": "order_id", "has_index": True, "parent_table_row_estimate": 5_000_000}])
        self.assertEqual(findings, [])

    def test_medium_for_small_table(self):
        findings = audit([{"column": "order_id", "has_index": False, "parent_table_row_estimate": 500}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
