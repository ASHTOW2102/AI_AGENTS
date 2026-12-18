import unittest

from agent import audit


class TestThumbnailGenerationBombAudit(unittest.TestCase):
    def test_flags_untrusted_uploads_without_limit(self):
        findings = audit([{"name": "p1", "has_decompressed_size_limit": False, "accepts_untrusted_uploads": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_limit(self):
        findings = audit([{"name": "p1", "has_decompressed_size_limit": True, "accepts_untrusted_uploads": True}])
        self.assertEqual(findings, [])

    def test_medium_for_trusted_source_without_limit(self):
        findings = audit([{"name": "p1", "has_decompressed_size_limit": False, "accepts_untrusted_uploads": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
