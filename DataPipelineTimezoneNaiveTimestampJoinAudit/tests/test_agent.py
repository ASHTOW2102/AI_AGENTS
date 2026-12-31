import unittest

from agent import audit


class TestDataPipelineTimezoneNaiveTimestampJoinAudit(unittest.TestCase):
    def test_financial_reporting_mismatch_is_high(self):
        findings = audit([{
            "join_name": "orders_to_payments",
            "left_source_timezone_naive": True,
            "right_source_timezone_naive": False,
            "join_key_includes_time_component": True,
            "feeds_financial_reporting": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_both_aware(self):
        findings = audit([{
            "join_name": "orders_to_payments",
            "left_source_timezone_naive": False,
            "right_source_timezone_naive": False,
            "join_key_includes_time_component": True,
            "feeds_financial_reporting": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
