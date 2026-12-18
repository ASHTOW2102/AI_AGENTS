import unittest

from agent import audit


class TestFileUploadExtensionSpoofAudit(unittest.TestCase):
    def test_flags_executable_extension_without_validation(self):
        findings = audit([{"name": "h1", "validates_content_type_by_magic_bytes": False, "allows_executable_extensions": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_validation(self):
        findings = audit([{"name": "h1", "validates_content_type_by_magic_bytes": True, "allows_executable_extensions": True}])
        self.assertEqual(findings, [])

    def test_medium_without_executable_extensions(self):
        findings = audit([{"name": "h1", "validates_content_type_by_magic_bytes": False, "allows_executable_extensions": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
