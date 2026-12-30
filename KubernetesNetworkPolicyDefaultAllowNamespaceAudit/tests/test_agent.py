import unittest

from agent import audit


class TestKubernetesNetworkPolicyDefaultAllowNamespaceAudit(unittest.TestCase):
    def test_sensitive_multi_tenant_is_high(self):
        findings = audit([{
            "namespace_name": "payments",
            "has_default_deny_network_policy": False,
            "hosts_sensitive_workload": True,
            "pod_count": 40,
            "is_multi_tenant_cluster": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_default_deny_present(self):
        findings = audit([{
            "namespace_name": "payments",
            "has_default_deny_network_policy": True,
            "hosts_sensitive_workload": True,
            "pod_count": 40,
            "is_multi_tenant_cluster": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
