import unittest

from agent import audit


class TestCIArtifactCachePoisoningCrossBranchAudit(unittest.TestCase):
    def test_fork_pr_deploy_from_cache_is_high(self):
        findings = audit([{
            "pipeline_name": "frontend-build",
            "cache_key_includes_branch_trust_level": False,
            "accepts_fork_pr_builds": True,
            "cache_shared_across_branches": True,
            "deploys_from_cached_artifact": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_trust_level_in_key(self):
        findings = audit([{
            "pipeline_name": "frontend-build",
            "cache_key_includes_branch_trust_level": True,
            "accepts_fork_pr_builds": True,
            "cache_shared_across_branches": True,
            "deploys_from_cached_artifact": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
