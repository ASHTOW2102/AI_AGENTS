import unittest

from agent import audit


class TestDependencyUpdatePRAutoMergeUngatedAudit(unittest.TestCase):
    def test_flags_no_ci_gate(self):
        findings = audit([{"repo": "r1", "auto_merges_major_bumps": True, "requires_ci_pass": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_auto_merging_major(self):
        findings = audit([{"repo": "r1", "auto_merges_major_bumps": False, "requires_ci_pass": False}])
        self.assertEqual(findings, [])

    def test_medium_for_ci_gated_major_automerge(self):
        findings = audit([{"repo": "r1", "auto_merges_major_bumps": True, "requires_ci_pass": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
