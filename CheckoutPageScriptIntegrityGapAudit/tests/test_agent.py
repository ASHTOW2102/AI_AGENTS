import unittest

from agent import audit


class TestCheckoutPageScriptIntegrityGapAudit(unittest.TestCase):
    def test_flags_checkout_page_script(self):
        findings = audit([{"src": "s1.js", "has_integrity_hash": False, "is_third_party": True, "loads_on_checkout_page": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_integrity_hash(self):
        findings = audit([{"src": "s1.js", "has_integrity_hash": True, "is_third_party": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_checkout_script(self):
        findings = audit([{"src": "s1.js", "has_integrity_hash": False, "is_third_party": True, "loads_on_checkout_page": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
