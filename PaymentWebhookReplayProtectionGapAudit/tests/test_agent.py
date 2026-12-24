import unittest

from agent import audit


class TestPaymentWebhookReplayProtectionGapAudit(unittest.TestCase):
    def test_flags_fund_movement_no_dedupe(self):
        findings = audit([{"name": "h1", "dedupes_by_event_id": False, "triggers_fund_movement": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_dedupe(self):
        findings = audit([{"name": "h1", "dedupes_by_event_id": True, "triggers_fund_movement": True, "verifies_signature": True}])
        self.assertEqual(findings, [])

    def test_medium_for_no_signature_verification(self):
        findings = audit([{"name": "h1", "dedupes_by_event_id": True, "triggers_fund_movement": False, "verifies_signature": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
