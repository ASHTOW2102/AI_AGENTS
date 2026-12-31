import unittest

from agent import audit


class TestScheduledDataExportCompressionBombRiskAudit(unittest.TestCase):
    def test_untrusted_source_no_limits_is_high(self):
        findings = audit([{
            "job_name": "partner-file-import",
            "decompresses_external_archives": True,
            "has_decompressed_size_limit": False,
            "has_compression_ratio_limit": False,
            "archive_source_is_untrusted": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_size_limit(self):
        findings = audit([{
            "job_name": "partner-file-import",
            "decompresses_external_archives": True,
            "has_decompressed_size_limit": True,
            "has_compression_ratio_limit": False,
            "archive_source_is_untrusted": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
