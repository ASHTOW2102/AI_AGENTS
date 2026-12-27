import unittest

from agent import audit


class TestDataRetentionLegalHoldOverrideGapAudit(unittest.TestCase):
    def test_unregistered_hold_deletable_is_high(self):
        findings = audit([{
            "record_id": "case-4821-emails",
            "under_legal_hold": True,
            "retention_policy_marks_deletable": True,
            "hold_registered_in_deletion_system": False,
            "days_until_scheduled_deletion": 30,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_deletable(self):
        findings = audit([{
            "record_id": "case-4821-emails",
            "under_legal_hold": True,
            "retention_policy_marks_deletable": False,
            "hold_registered_in_deletion_system": False,
            "days_until_scheduled_deletion": 30,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
