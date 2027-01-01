import unittest

from agent import audit


class TestWebhookConsumerMissingReplayNonceCheckAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "no_nonce_replay_check": True, "payload_triggers_financial_action": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "no_nonce_replay_check": False, "payload_triggers_financial_action": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "no_nonce_replay_check": True, "payload_triggers_financial_action": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
