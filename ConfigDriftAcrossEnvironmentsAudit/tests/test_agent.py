import unittest

from agent import audit


class TestConfigDriftAcrossEnvironmentsAudit(unittest.TestCase):
    def test_flags_undocumented_security_drift(self):
        findings = audit([{"key_name": "k1", "staging_value": "off", "production_value": "on", "has_documented_reason": False, "is_security_relevant": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_documented(self):
        findings = audit([{"key_name": "k1", "staging_value": "off", "production_value": "on", "has_documented_reason": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonsecurity_drift(self):
        findings = audit([{"key_name": "k1", "staging_value": "1", "production_value": "2", "has_documented_reason": False, "is_security_relevant": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
