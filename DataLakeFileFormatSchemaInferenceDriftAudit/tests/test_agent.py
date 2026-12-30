import unittest

from agent import audit


class TestDataLakeFileFormatSchemaInferenceDriftAudit(unittest.TestCase):
    def test_drift_with_breakage_reports_is_high(self):
        findings = audit([{
            "table_name": "raw_events",
            "uses_schema_inference": True,
            "recent_inferred_schema_change_detected": True,
            "has_explicit_schema_enforcement": False,
            "downstream_breakage_reports": 2,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_schema_enforcement(self):
        findings = audit([{
            "table_name": "raw_events",
            "uses_schema_inference": True,
            "recent_inferred_schema_change_detected": True,
            "has_explicit_schema_enforcement": True,
            "downstream_breakage_reports": 2,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
