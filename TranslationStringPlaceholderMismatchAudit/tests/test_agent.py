import unittest

from agent import audit


class TestTranslationStringPlaceholderMismatchAudit(unittest.TestCase):
    def test_flags_missing_placeholder_in_error(self):
        findings = audit([{"key": "k1", "locale": "fr", "source_placeholders": ["{name}"], "translated_placeholders": [], "is_user_facing_error": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_matching(self):
        findings = audit([{"key": "k1", "locale": "fr", "source_placeholders": ["{name}"], "translated_placeholders": ["{name}"], "is_user_facing_error": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_error_mismatch(self):
        findings = audit([{"key": "k1", "locale": "fr", "source_placeholders": ["{name}"], "translated_placeholders": [], "is_user_facing_error": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
