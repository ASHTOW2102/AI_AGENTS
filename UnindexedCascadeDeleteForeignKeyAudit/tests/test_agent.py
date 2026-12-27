import unittest

from agent import audit


class TestUnindexedCascadeDeleteForeignKeyAudit(unittest.TestCase):
    def test_cascade_delete_large_table_is_high(self):
        findings = audit([{
            "constraint_name": "fk_orders_customer",
            "child_table": "orders",
            "child_table_row_count": 500000,
            "column_has_index": False,
            "has_cascade_delete": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_indexed(self):
        findings = audit([{
            "constraint_name": "fk_orders_customer",
            "child_table": "orders",
            "child_table_row_count": 500000,
            "column_has_index": True,
            "has_cascade_delete": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
