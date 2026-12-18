import unittest

from agent import audit


class TestClientSideFeatureGateTrustAudit(unittest.TestCase):
    def test_flags_billing_sensitive_client_only_gate(self):
        findings = audit([{"name": "g1", "enforced_server_side": False, "is_billing_sensitive": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_server_enforced(self):
        findings = audit([{"name": "g1", "enforced_server_side": True, "is_billing_sensitive": True}])
        self.assertEqual(findings, [])

    def test_low_for_non_sensitive_client_only_gate(self):
        findings = audit([{"name": "g1", "enforced_server_side": False, "is_billing_sensitive": False, "is_security_sensitive": False}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
