import unittest

from agent import audit


class TestScheduledReportDeliverySilentFailureAudit(unittest.TestCase):
    def test_flags_zero_notified(self):
        findings = audit([{"name": "r1", "marked_successful": True, "recipients_notified": 0, "expected_recipients": 10}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_all_notified(self):
        findings = audit([{"name": "r1", "marked_successful": True, "recipients_notified": 10, "expected_recipients": 10}])
        self.assertEqual(findings, [])

    def test_medium_for_partial_notification(self):
        findings = audit([{"name": "r1", "marked_successful": True, "recipients_notified": 4, "expected_recipients": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
