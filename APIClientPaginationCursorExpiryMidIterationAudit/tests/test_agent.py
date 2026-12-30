import unittest

from agent import audit


class TestAPIClientPaginationCursorExpiryMidIterationAudit(unittest.TestCase):
    def test_billing_feed_treated_as_complete_is_high(self):
        findings = audit([{
            "client_name": "usage-export-job",
            "cursor_ttl_minutes": 15,
            "p99_full_iteration_minutes": 40,
            "treats_cursor_rejection_as_end_of_data": True,
            "result_feeds_billing_or_compliance": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_ttl_sufficient(self):
        findings = audit([{
            "client_name": "usage-export-job",
            "cursor_ttl_minutes": 60,
            "p99_full_iteration_minutes": 40,
            "treats_cursor_rejection_as_end_of_data": True,
            "result_feeds_billing_or_compliance": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
