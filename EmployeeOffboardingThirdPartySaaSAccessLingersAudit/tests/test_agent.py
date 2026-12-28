import unittest

from agent import audit


class TestEmployeeOffboardingThirdPartySaaSAccessLingersAudit(unittest.TestCase):
    def test_sensitive_tool_long_overdue_is_high(self):
        findings = audit([{
            "employee_id": "emp-5523",
            "is_offboarded": True,
            "tool_connected_to_sso": False,
            "days_since_offboarding": 21,
            "tool_name": "legacy-crm",
            "tool_has_sensitive_data": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sso_connected(self):
        findings = audit([{
            "employee_id": "emp-5523",
            "is_offboarded": True,
            "tool_connected_to_sso": True,
            "days_since_offboarding": 21,
            "tool_name": "legacy-crm",
            "tool_has_sensitive_data": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
