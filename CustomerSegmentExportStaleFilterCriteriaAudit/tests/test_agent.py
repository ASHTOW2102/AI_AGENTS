import unittest

from agent import audit


class TestCustomerSegmentExportStaleFilterCriteriaAudit(unittest.TestCase):
    def test_active_large_campaign_is_high(self):
        findings = audit([{
            "segment_name": "high-value-renewals",
            "filter_last_reviewed_days_ago": 200,
            "underlying_rule_changed_since_review": True,
            "is_actively_used_in_campaigns": True,
            "recipient_count": 50000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_rule_unchanged(self):
        findings = audit([{
            "segment_name": "high-value-renewals",
            "filter_last_reviewed_days_ago": 200,
            "underlying_rule_changed_since_review": False,
            "is_actively_used_in_campaigns": True,
            "recipient_count": 50000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
