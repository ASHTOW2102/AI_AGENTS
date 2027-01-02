import unittest

from agent import audit


class TestCustomerSupportTicketAutoCloseIgnoresPendingReplyAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "auto_close_on_inactivity_timer": True, "does_not_check_for_agent_pending_reply": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "auto_close_on_inactivity_timer": False, "does_not_check_for_agent_pending_reply": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "auto_close_on_inactivity_timer": True, "does_not_check_for_agent_pending_reply": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
