import unittest

from agent import audit


class TestServiceMeshMTLSCoverageGapAudit(unittest.TestCase):
    def test_flags_disabled_for_sensitive(self):
        findings = audit([{"name": "s1", "mtls_mode": "disabled", "handles_sensitive_data": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_strict(self):
        findings = audit([{"name": "s1", "mtls_mode": "strict", "handles_sensitive_data": True}])
        self.assertEqual(findings, [])

    def test_medium_for_permissive(self):
        findings = audit([{"name": "s1", "mtls_mode": "permissive", "handles_sensitive_data": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
