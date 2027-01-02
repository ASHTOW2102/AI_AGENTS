import unittest

from agent import audit


class TestDataExportAPIRespectsRowLimitNotByteLimitAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "caps_rows_not_response_bytes": True, "rows_can_contain_large_blob_fields": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "caps_rows_not_response_bytes": False, "rows_can_contain_large_blob_fields": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "caps_rows_not_response_bytes": True, "rows_can_contain_large_blob_fields": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
