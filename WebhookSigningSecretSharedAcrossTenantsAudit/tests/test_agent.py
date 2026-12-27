import unittest

from agent import audit


class TestWebhookSigningSecretSharedAcrossTenantsAudit(unittest.TestCase):
    def test_shared_secret_no_tenant_validation_is_high(self):
        findings = audit([{
            "system_name": "events-webhook-dispatcher",
            "is_multi_tenant": True,
            "uses_per_tenant_signing_secret": False,
            "tenant_count": 500,
            "validates_tenant_id_in_payload": False,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_per_tenant_secret(self):
        findings = audit([{
            "system_name": "events-webhook-dispatcher",
            "is_multi_tenant": True,
            "uses_per_tenant_signing_secret": True,
            "tenant_count": 500,
            "validates_tenant_id_in_payload": False,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
