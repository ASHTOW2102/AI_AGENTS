import unittest

from agent import audit


class TestDatabaseConnectionStringCredentialInCodeHistoryAudit(unittest.TestCase):
    def test_public_unrotated_unrewritten_is_high(self):
        findings = audit([{
            "repo_name": "internal-tools",
            "credential_found_in_git_history": True,
            "credential_was_rotated_after_removal": False,
            "repo_is_public": True,
            "history_was_rewritten_to_purge": False,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_rotated(self):
        findings = audit([{
            "repo_name": "internal-tools",
            "credential_found_in_git_history": True,
            "credential_was_rotated_after_removal": True,
            "repo_is_public": True,
            "history_was_rewritten_to_purge": False,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
