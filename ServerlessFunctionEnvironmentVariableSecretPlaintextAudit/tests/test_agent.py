import unittest

from agent import audit


class TestServerlessFunctionEnvironmentVariableSecretPlaintextAudit(unittest.TestCase):
    def test_in_deploy_logs_wide_access_is_high(self):
        findings = audit([{
            "function_name": "payment-webhook-handler",
            "has_plaintext_secret_env_var": True,
            "secret_appears_in_deploy_logs": True,
            "console_access_user_count": 25,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_using_secrets_manager(self):
        findings = audit([{
            "function_name": "payment-webhook-handler",
            "has_plaintext_secret_env_var": False,
            "secret_appears_in_deploy_logs": True,
            "console_access_user_count": 25,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
