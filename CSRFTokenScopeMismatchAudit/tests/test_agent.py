import unittest

from agent import audit


class TestCSRFTokenScopeMismatchAudit(unittest.TestCase):
    def test_flags_missing_csrf_token(self):
        findings = audit([{"name": "f1", "has_csrf_token": False, "is_state_changing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_form_scoped_token(self):
        findings = audit([{"name": "f1", "has_csrf_token": True, "token_scope": "form", "is_state_changing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_session_wide_scope(self):
        findings = audit([{"name": "f1", "has_csrf_token": True, "token_scope": "session_wide", "is_state_changing": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
