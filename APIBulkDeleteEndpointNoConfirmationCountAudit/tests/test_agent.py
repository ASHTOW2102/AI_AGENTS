import unittest

from agent import audit


class TestAPIBulkDeleteEndpointNoConfirmationCountAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "bulk_delete_accepts_wildcard_filter": True, "no_preview_count_returned": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "bulk_delete_accepts_wildcard_filter": False, "no_preview_count_returned": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "bulk_delete_accepts_wildcard_filter": True, "no_preview_count_returned": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
