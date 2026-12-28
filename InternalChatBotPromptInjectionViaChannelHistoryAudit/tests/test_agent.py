import unittest

from agent import audit


class TestInternalChatBotPromptInjectionViaChannelHistoryAudit(unittest.TestCase):
    def test_tool_access_open_channel_is_high(self):
        findings = audit([{
            "bot_name": "ops-assistant",
            "includes_raw_channel_history_in_prompt": True,
            "sanitizes_embedded_instructions": False,
            "has_tool_execution_access": True,
            "channel_membership_is_open": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sanitized(self):
        findings = audit([{
            "bot_name": "ops-assistant",
            "includes_raw_channel_history_in_prompt": True,
            "sanitizes_embedded_instructions": True,
            "has_tool_execution_access": True,
            "channel_membership_is_open": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
