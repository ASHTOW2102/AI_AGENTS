import unittest

from agent import audit


class TestInternalServiceMeshMTLSOptOutFlagLeftEnabledAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "mtls_opt_out_flag_enabled": True, "handles_cross_team_traffic": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "mtls_opt_out_flag_enabled": False, "handles_cross_team_traffic": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "mtls_opt_out_flag_enabled": True, "handles_cross_team_traffic": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
