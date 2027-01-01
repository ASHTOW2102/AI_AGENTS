import unittest

from agent import audit


class TestScheduledReportEmailAttachmentSizeLimitSilentDropAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "attachment_can_exceed_mail_limit": True, "failure_not_reported_to_recipient": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "attachment_can_exceed_mail_limit": False, "failure_not_reported_to_recipient": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "attachment_can_exceed_mail_limit": True, "failure_not_reported_to_recipient": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
