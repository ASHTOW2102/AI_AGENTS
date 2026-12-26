import unittest

from agent import audit


class TestServiceAccountCrossProjectAccessAudit(unittest.TestCase):
    def test_flags_cross_project_admin(self):
        findings = audit([{"name": "sa1", "home_project": "p1", "granted_projects": ["p1", "p2"], "has_admin_role_elsewhere": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_home_project(self):
        findings = audit([{"name": "sa1", "home_project": "p1", "granted_projects": ["p1"], "has_admin_role_elsewhere": False}])
        self.assertEqual(findings, [])

    def test_medium_for_cross_project_nonadmin(self):
        findings = audit([{"name": "sa1", "home_project": "p1", "granted_projects": ["p1", "p2"], "has_admin_role_elsewhere": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
