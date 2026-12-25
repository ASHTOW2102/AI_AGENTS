import unittest

from agent import audit


class TestNotificationPreferenceOverrideBypassAudit(unittest.TestCase):
    def test_flags_marketing_bypass(self):
        findings = audit([{"name": "c1", "respects_opt_out": False, "is_marketing": True, "channel": "sms"}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_respected(self):
        findings = audit([{"name": "c1", "respects_opt_out": True, "is_marketing": True, "channel": "sms"}])
        self.assertEqual(findings, [])

    def test_medium_for_transactional_bypass(self):
        findings = audit([{"name": "c1", "respects_opt_out": False, "is_marketing": False, "channel": "email"}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
