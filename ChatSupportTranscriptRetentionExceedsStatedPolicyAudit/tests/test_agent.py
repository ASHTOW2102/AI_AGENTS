import unittest

from agent import audit


class TestChatSupportTranscriptRetentionExceedsStatedPolicyAudit(unittest.TestCase):
    def test_pii_large_batch_overdue_is_high(self):
        findings = audit([{
            "transcript_batch_id": "2024-q1-batch",
            "age_days": 400,
            "stated_retention_policy_days": 180,
            "contains_pii": True,
            "record_count": 50000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_policy(self):
        findings = audit([{
            "transcript_batch_id": "2024-q1-batch",
            "age_days": 100,
            "stated_retention_policy_days": 180,
            "contains_pii": True,
            "record_count": 50000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
