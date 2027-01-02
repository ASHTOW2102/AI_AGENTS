import unittest

from agent import audit


class TestAPIErrorResponseInconsistentSchemaAcrossEndpointsAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "error_schema_differs_by_endpoint": True, "no_shared_error_contract_documented": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "error_schema_differs_by_endpoint": False, "no_shared_error_contract_documented": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "error_schema_differs_by_endpoint": True, "no_shared_error_contract_documented": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
