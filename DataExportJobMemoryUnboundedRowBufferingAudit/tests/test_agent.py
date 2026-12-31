import unittest

from agent import audit


class TestDataExportJobMemoryUnboundedRowBufferingAudit(unittest.TestCase):
    def test_exceeds_available_memory_is_high(self):
        findings = audit([{
            "job_name": "nightly-customer-export",
            "streams_rows_instead_of_buffering": False,
            "source_table_row_count": 20_000_000,
            "average_row_size_bytes": 200,
            "job_available_memory_mb": 1024,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_streaming(self):
        findings = audit([{
            "job_name": "nightly-customer-export",
            "streams_rows_instead_of_buffering": True,
            "source_table_row_count": 20_000_000,
            "average_row_size_bytes": 200,
            "job_available_memory_mb": 1024,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
