import unittest

from agent import audit


class TestArchiveExtractionPathTraversalAudit(unittest.TestCase):
    def test_flags_untrusted_archive_without_validation(self):
        findings = audit([{"name": "e1", "validates_entry_paths": False, "extracts_untrusted_archives": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_validation(self):
        findings = audit([{"name": "e1", "validates_entry_paths": True, "extracts_untrusted_archives": True}])
        self.assertEqual(findings, [])

    def test_medium_for_trusted_source(self):
        findings = audit([{"name": "e1", "validates_entry_paths": False, "extracts_untrusted_archives": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
