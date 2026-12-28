import unittest

from agent import audit


class TestAPIBatchEndpointPartialFailureStatusCodeAudit(unittest.TestCase):
    def test_undocumented_with_reports_is_high(self):
        findings = audit([{
            "endpoint_name": "bulk-update-contacts",
            "returns_200_on_partial_failure": True,
            "documents_per_item_status_field": False,
            "recent_silent_failure_reports": 4,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_status_code_reflects_failure(self):
        findings = audit([{
            "endpoint_name": "bulk-update-contacts",
            "returns_200_on_partial_failure": False,
            "documents_per_item_status_field": False,
            "recent_silent_failure_reports": 4,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
