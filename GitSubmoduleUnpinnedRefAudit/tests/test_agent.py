import unittest

from agent import audit


class TestGitSubmoduleUnpinnedRefAudit(unittest.TestCase):
    def test_flags_third_party_branch_tracking(self):
        findings = audit([{"path": "vendor/lib", "tracks_branch": True, "is_third_party": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_pinned(self):
        findings = audit([{"path": "vendor/lib", "tracks_branch": False, "is_third_party": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_branch_tracking(self):
        findings = audit([{"path": "libs/shared", "tracks_branch": True, "is_third_party": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
