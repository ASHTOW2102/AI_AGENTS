import unittest

from agent import audit


class TestOAuthRefreshTokenRotationGapAudit(unittest.TestCase):
    def test_flags_long_lived_no_rotation(self):
        findings = audit([{"name": "c1", "rotates_on_use": False, "refresh_token_lifetime_days": 180}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_rotates(self):
        findings = audit([{"name": "c1", "rotates_on_use": True, "refresh_token_lifetime_days": 180}])
        self.assertEqual(findings, [])

    def test_medium_for_no_reuse_detection(self):
        findings = audit([{"name": "c1", "rotates_on_use": False, "refresh_token_lifetime_days": 10, "detects_reuse": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_with_reuse_detection(self):
        findings = audit([{"name": "c1", "rotates_on_use": False, "refresh_token_lifetime_days": 10, "detects_reuse": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
