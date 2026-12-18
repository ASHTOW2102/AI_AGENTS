import unittest

from agent import audit


class TestRedirectOpenURLAudit(unittest.TestCase):
    def test_flags_auth_flow_open_redirect(self):
        findings = audit([{"name": "r1", "destination_from_user_input": True, "validates_against_allowlist": False, "is_used_in_auth_flow": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_allowlist(self):
        findings = audit([{"name": "r1", "destination_from_user_input": True, "validates_against_allowlist": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_auth_redirect(self):
        findings = audit([{"name": "r1", "destination_from_user_input": True, "validates_against_allowlist": False, "is_used_in_auth_flow": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
