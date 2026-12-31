import unittest

from agent import audit


class TestAPIRequestSignatureClockSkewToleranceTooWideAudit(unittest.TestCase):
    def test_wide_tolerance_state_changing_is_high(self):
        findings = audit([{
            "api_name": "transfer-funds-api",
            "timestamp_tolerance_seconds": 600,
            "typical_client_clock_drift_seconds": 5,
            "protects_state_changing_operation": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_tight_tolerance(self):
        findings = audit([{
            "api_name": "transfer-funds-api",
            "timestamp_tolerance_seconds": 15,
            "typical_client_clock_drift_seconds": 5,
            "protects_state_changing_operation": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
