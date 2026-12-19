import unittest

from agent import audit


class TestAdminPanelDefaultPathAudit(unittest.TestCase):
    def test_flags_open_default_path(self):
        findings = audit([{"path": "/admin", "is_restricted_to_internal_network": False, "requires_authentication": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_restricted(self):
        findings = audit([{"path": "/admin", "is_restricted_to_internal_network": True, "requires_authentication": False}])
        self.assertEqual(findings, [])

    def test_medium_when_authenticated_but_internet_facing(self):
        findings = audit([{"path": "/admin", "is_restricted_to_internal_network": False, "requires_authentication": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
