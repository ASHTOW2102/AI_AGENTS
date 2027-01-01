import unittest

from agent import audit


class TestScheduledCacheWarmJobRaceWithDeploymentAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "runs_independently_of_deploy_pipeline": True, "warms_cache_keyed_by_build_version": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "runs_independently_of_deploy_pipeline": False, "warms_cache_keyed_by_build_version": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "runs_independently_of_deploy_pipeline": True, "warms_cache_keyed_by_build_version": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
