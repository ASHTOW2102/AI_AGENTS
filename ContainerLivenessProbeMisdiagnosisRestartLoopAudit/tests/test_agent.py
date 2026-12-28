import unittest

from agent import audit


class TestContainerLivenessProbeMisdiagnosisRestartLoopAudit(unittest.TestCase):
    def test_restart_loop_during_outage_is_high(self):
        findings = audit([{
            "service_name": "checkout-api",
            "liveness_checks_external_dependency": True,
            "recent_restart_count_24h": 14,
            "dependency_had_recent_outage": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_checking_own_health(self):
        findings = audit([{
            "service_name": "checkout-api",
            "liveness_checks_external_dependency": False,
            "recent_restart_count_24h": 14,
            "dependency_had_recent_outage": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
