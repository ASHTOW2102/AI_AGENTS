import unittest

from agent import audit


class TestTerraformStateLockTimeoutConcurrentApplyAudit(unittest.TestCase):
    def test_concurrent_production_is_high(self):
        findings = audit([{
            "pipeline_name": "infra-prod-apply",
            "lock_timeout_seconds": 60,
            "p99_apply_duration_seconds": 300,
            "allows_concurrent_pipeline_triggers": True,
            "manages_production": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_timeout_sufficient(self):
        findings = audit([{
            "pipeline_name": "infra-prod-apply",
            "lock_timeout_seconds": 600,
            "p99_apply_duration_seconds": 300,
            "allows_concurrent_pipeline_triggers": True,
            "manages_production": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
