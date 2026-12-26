import unittest

from agent import audit


class TestAPISchemaOptionalFieldBecameRequiredAudit(unittest.TestCase):
    def test_flags_high_omission_rate(self):
        findings = audit([{"field": "email", "became_required": True, "pct_clients_omitting_field": 12}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_no_omission(self):
        findings = audit([{"field": "email", "became_required": True, "pct_clients_omitting_field": 0}])
        self.assertEqual(findings, [])

    def test_medium_for_low_omission_rate(self):
        findings = audit([{"field": "email", "became_required": True, "pct_clients_omitting_field": 1}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
