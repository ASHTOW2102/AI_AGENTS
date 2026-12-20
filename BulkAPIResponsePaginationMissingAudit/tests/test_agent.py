import unittest

from agent import audit


class TestBulkAPIResponsePaginationMissingAudit(unittest.TestCase):
    def test_flags_large_unbounded_table(self):
        findings = audit([{"name": "e1", "supports_pagination": False, "table_row_estimate": 500000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_pagination(self):
        findings = audit([{"name": "e1", "supports_pagination": True, "table_row_estimate": 500000}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_table(self):
        findings = audit([{"name": "e1", "supports_pagination": False, "table_row_estimate": 5000}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
