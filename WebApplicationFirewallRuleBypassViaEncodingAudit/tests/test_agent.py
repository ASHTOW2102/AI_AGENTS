import unittest

from agent import audit


class TestWebApplicationFirewallRuleBypassViaEncodingAudit(unittest.TestCase):
    def test_critical_endpoint_recent_bypass_is_high(self):
        findings = audit([{
            "rule_set_name": "sqli-ruleset",
            "normalizes_encoding_before_matching": False,
            "recent_encoded_bypass_detected": True,
            "protects_critical_endpoint": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_normalized(self):
        findings = audit([{
            "rule_set_name": "sqli-ruleset",
            "normalizes_encoding_before_matching": True,
            "recent_encoded_bypass_detected": True,
            "protects_critical_endpoint": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
