import unittest

from agent import audit


class TestMultiFactorAuthRecoveryCodeSingleUseViolationAudit(unittest.TestCase):
    def test_reuse_detected_on_sensitive_path_is_high(self):
        findings = audit([{
            "system_name": "account-recovery",
            "marks_code_consumed_on_use": False,
            "recent_reuse_detected_count": 2,
            "protects_account_takeover_sensitive_path": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_single_use_enforced(self):
        findings = audit([{
            "system_name": "account-recovery",
            "marks_code_consumed_on_use": True,
            "recent_reuse_detected_count": 2,
            "protects_account_takeover_sensitive_path": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
