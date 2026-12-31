import unittest

from agent import audit


class TestAdminPanelExportCSVFormulaInjectionAudit(unittest.TestCase):
    def test_finance_staff_opens_unescaped_is_high(self):
        findings = audit([{
            "export_name": "customer-notes-export",
            "escapes_leading_formula_characters": False,
            "includes_user_supplied_text_fields": True,
            "exported_by_finance_or_admin_staff": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_escaped(self):
        findings = audit([{
            "export_name": "customer-notes-export",
            "escapes_leading_formula_characters": True,
            "includes_user_supplied_text_fields": True,
            "exported_by_finance_or_admin_staff": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
