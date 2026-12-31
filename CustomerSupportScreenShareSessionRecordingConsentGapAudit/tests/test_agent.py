import unittest

from agent import audit


class TestCustomerSupportScreenShareSessionRecordingConsentGapAudit(unittest.TestCase):
    def test_sensitive_data_retained_no_consent_is_high(self):
        findings = audit([{
            "session_id": "sess-4471",
            "was_recorded": True,
            "explicit_consent_obtained": False,
            "customer_screen_shared_sensitive_data": True,
            "recording_retained_long_term": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_consent(self):
        findings = audit([{
            "session_id": "sess-4471",
            "was_recorded": True,
            "explicit_consent_obtained": True,
            "customer_screen_shared_sensitive_data": True,
            "recording_retained_long_term": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
