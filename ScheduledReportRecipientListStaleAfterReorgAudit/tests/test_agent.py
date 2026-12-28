import unittest

from agent import audit


class TestScheduledReportRecipientListStaleAfterReorgAudit(unittest.TestCase):
    def test_sensitive_long_stale_is_high(self):
        findings = audit([{
            "report_name": "exec-revenue-summary",
            "stale_recipient_count_after_reorg": 4,
            "contains_sensitive_data": True,
            "days_since_reorg": 60,
            "recipient_list_last_reviewed_days_ago": 200,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_no_stale_recipients(self):
        findings = audit([{
            "report_name": "exec-revenue-summary",
            "stale_recipient_count_after_reorg": 0,
            "contains_sensitive_data": True,
            "days_since_reorg": 60,
            "recipient_list_last_reviewed_days_ago": 200,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
