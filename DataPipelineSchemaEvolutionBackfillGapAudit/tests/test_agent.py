import unittest

from agent import audit


class TestDataPipelineSchemaEvolutionBackfillGapAudit(unittest.TestCase):
    def test_unbackfilled_aggregate_column_is_high(self):
        findings = audit([{
            "table_name": "orders",
            "new_column_name": "estimated_margin",
            "is_derived_column": True,
            "historical_rows_backfilled": False,
            "historical_row_count": 2_000_000,
            "used_in_aggregate_queries": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_backfilled(self):
        findings = audit([{
            "table_name": "orders",
            "new_column_name": "estimated_margin",
            "is_derived_column": True,
            "historical_rows_backfilled": True,
            "historical_row_count": 2_000_000,
            "used_in_aggregate_queries": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
