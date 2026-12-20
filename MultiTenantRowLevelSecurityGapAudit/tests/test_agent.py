import unittest

from agent import audit


class TestMultiTenantRowLevelSecurityGapAudit(unittest.TestCase):
    def test_flags_sensitive_table_without_rls(self):
        findings = audit([{"name": "t1", "has_row_level_security": False, "relies_on_app_layer_filtering_only": True, "stores_sensitive_data": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_rls(self):
        findings = audit([{"name": "t1", "has_row_level_security": True, "relies_on_app_layer_filtering_only": True, "stores_sensitive_data": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonsensitive_table(self):
        findings = audit([{"name": "t1", "has_row_level_security": False, "relies_on_app_layer_filtering_only": True, "stores_sensitive_data": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
