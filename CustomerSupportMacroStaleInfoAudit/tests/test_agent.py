import unittest

from agent import audit


class TestCustomerSupportMacroStaleInfoAudit(unittest.TestCase):
    def test_flags_used_old_pricing_macro(self):
        findings = audit([{"name": "m1", "references_old_pricing": True, "usage_last_30_days": 5}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_unused(self):
        findings = audit([{"name": "m1", "references_old_pricing": True, "usage_last_30_days": 0}])
        self.assertEqual(findings, [])

    def test_medium_for_used_deprecated_feature_macro(self):
        findings = audit([{"name": "m1", "references_deprecated_feature": True, "usage_last_30_days": 3}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
