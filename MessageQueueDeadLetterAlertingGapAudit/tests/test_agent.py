import unittest

from agent import audit


class TestMessageQueueDeadLetterAlertingGapAudit(unittest.TestCase):
    def test_growing_customer_facing_no_alert_is_high(self):
        findings = audit([{
            "queue_name": "order-events",
            "dlq_message_count": 340,
            "has_dlq_alert_configured": False,
            "dlq_growth_rate_per_hour": 12,
            "is_customer_facing": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_alert_configured(self):
        findings = audit([{
            "queue_name": "order-events",
            "dlq_message_count": 340,
            "has_dlq_alert_configured": True,
            "dlq_growth_rate_per_hour": 12,
            "is_customer_facing": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
