import unittest

from agent import audit


class TestGitHistorySecretLeakAudit(unittest.TestCase):
    def test_flags_unrotated_removed_secret(self):
        findings = audit([{"name": "r1", "secret_in_head": False, "secret_in_history": True, "secret_was_rotated": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_rotated(self):
        findings = audit([{"name": "r1", "secret_in_head": False, "secret_in_history": True, "secret_was_rotated": True}])
        self.assertEqual(findings, [])

    def test_medium_when_still_in_head(self):
        findings = audit([{"name": "r1", "secret_in_head": True, "secret_in_history": True, "secret_was_rotated": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
