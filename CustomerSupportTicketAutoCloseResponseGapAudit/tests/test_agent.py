import unittest

from agent import audit


class TestCustomerSupportTicketAutoCloseResponseGapAudit(unittest.TestCase):
    def test_flags_closed_after_customer_message(self):
        findings = audit([{"ticket_id": "t1", "auto_closed_on_inactivity": True, "last_message_was_from_agent": False, "customer_confirmed_resolution": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_confirmed(self):
        findings = audit([{"ticket_id": "t1", "auto_closed_on_inactivity": True, "last_message_was_from_agent": False, "customer_confirmed_resolution": True}])
        self.assertEqual(findings, [])

    def test_medium_for_closed_after_agent_message(self):
        findings = audit([{"ticket_id": "t1", "auto_closed_on_inactivity": True, "last_message_was_from_agent": True, "customer_confirmed_resolution": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
