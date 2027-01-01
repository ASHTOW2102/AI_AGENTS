import unittest

from agent import audit


class TestThirdPartyWidgetScriptIntegrityHashMissingAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "no_subresource_integrity_hash": True, "loaded_on_checkout_page": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "no_subresource_integrity_hash": False, "loaded_on_checkout_page": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "no_subresource_integrity_hash": True, "loaded_on_checkout_page": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
