import unittest

from agent import audit


class TestThirdPartyPixelDataSharingConsentGapAudit(unittest.TestCase):
    def test_flags_regulated_pii_sharing(self):
        findings = audit([{"name": "p1", "fires_before_consent": True, "shares_pii": True, "applies_in_regulated_region": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_consent_gated(self):
        findings = audit([{"name": "p1", "fires_before_consent": False, "shares_pii": True, "applies_in_regulated_region": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonregulated_early_fire(self):
        findings = audit([{"name": "p1", "fires_before_consent": True, "shares_pii": False, "applies_in_regulated_region": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
