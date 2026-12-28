import unittest

from agent import audit


class TestDataWarehouseSlowlyChangingDimensionTypeConfusionAudit(unittest.TestCase):
    def test_frequent_changes_historical_reporting_is_high(self):
        findings = audit([{
            "dimension_table": "dim_sales_territory",
            "scd_implementation_type": "type1",
            "downstream_reports_assume_type2": True,
            "attribute_change_frequency_per_month": 8,
            "used_in_historical_reporting": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_type2(self):
        findings = audit([{
            "dimension_table": "dim_sales_territory",
            "scd_implementation_type": "type2",
            "downstream_reports_assume_type2": True,
            "attribute_change_frequency_per_month": 8,
            "used_in_historical_reporting": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
