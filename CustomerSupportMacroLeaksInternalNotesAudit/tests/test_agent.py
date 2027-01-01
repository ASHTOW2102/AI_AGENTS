import unittest

from agent import audit


class TestCustomerSupportMacroLeaksInternalNotesAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "includes_internal_notes_placeholder": True, "sent_directly_to_customer": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "includes_internal_notes_placeholder": False, "sent_directly_to_customer": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "includes_internal_notes_placeholder": True, "sent_directly_to_customer": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
