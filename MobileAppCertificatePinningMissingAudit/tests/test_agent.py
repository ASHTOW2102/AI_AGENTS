import unittest

from agent import audit


class TestMobileAppCertificatePinningMissingAudit(unittest.TestCase):
    def test_flags_payment_client_without_pinning(self):
        findings = audit([{"name": "c1", "pins_certificate": False, "carries_payment_data": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_pinning(self):
        findings = audit([{"name": "c1", "pins_certificate": True, "carries_payment_data": True}])
        self.assertEqual(findings, [])

    def test_low_for_nonsensitive_client(self):
        findings = audit([{"name": "c1", "pins_certificate": False, "carries_auth_tokens": False, "carries_payment_data": False}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
