import unittest

from agent import audit


class TestAPIConsumerPaginationLimitParameterUncappedAudit(unittest.TestCase):
    def test_public_large_table_is_high(self):
        findings = audit([{
            "endpoint_name": "list-transactions",
            "caller_controls_page_size": True,
            "has_server_enforced_max_page_size": False,
            "is_publicly_reachable": True,
            "backing_table_row_count": 5_000_000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_cap(self):
        findings = audit([{
            "endpoint_name": "list-transactions",
            "caller_controls_page_size": True,
            "has_server_enforced_max_page_size": True,
            "is_publicly_reachable": True,
            "backing_table_row_count": 5_000_000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
