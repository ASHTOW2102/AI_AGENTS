import unittest

from agent import audit


class TestScheduledMaintenanceWindowCustomerNotificationGapAudit(unittest.TestCase):
    def test_flags_no_notification(self):
        findings = audit([{"name": "m1", "causes_downtime": True, "notification_sent_hours_ahead": 0, "required_notice_hours": 24}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_sufficient_notice(self):
        findings = audit([{"name": "m1", "causes_downtime": True, "notification_sent_hours_ahead": 48, "required_notice_hours": 24}])
        self.assertEqual(findings, [])

    def test_medium_for_short_notice(self):
        findings = audit([{"name": "m1", "causes_downtime": True, "notification_sent_hours_ahead": 5, "required_notice_hours": 24}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_without_downtime(self):
        findings = audit([{"name": "m1", "causes_downtime": False, "notification_sent_hours_ahead": 0, "required_notice_hours": 24}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
