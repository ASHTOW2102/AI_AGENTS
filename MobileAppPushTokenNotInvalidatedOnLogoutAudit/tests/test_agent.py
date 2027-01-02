import unittest

from agent import audit


class TestMobileAppPushTokenNotInvalidatedOnLogoutAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "push_token_persists_after_logout": True, "token_tied_to_previous_account_identity": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "push_token_persists_after_logout": False, "token_tied_to_previous_account_identity": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "push_token_persists_after_logout": True, "token_tied_to_previous_account_identity": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
