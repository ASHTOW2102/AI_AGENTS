import unittest

from agent import audit


class TestPostLoginSessionTokenReissueGapAudit(unittest.TestCase):
    def test_flags_anonymous_pre_session_reuse(self):
        findings = audit([{"name": "f1", "reissues_session_on_login": False, "allows_anonymous_pre_session": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_reissued(self):
        findings = audit([{"name": "f1", "reissues_session_on_login": True}])
        self.assertEqual(findings, [])

    def test_medium_without_anonymous_presession(self):
        findings = audit([{"name": "f1", "reissues_session_on_login": False, "allows_anonymous_pre_session": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
