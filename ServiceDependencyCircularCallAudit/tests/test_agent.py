import unittest

from agent import audit


class TestServiceDependencyCircularCallAudit(unittest.TestCase):
    def test_flags_direct_cycle(self):
        findings = audit([
            {"caller": "a", "callee": "b"},
            {"caller": "b", "callee": "a"},
        ])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_acyclic_graph(self):
        findings = audit([
            {"caller": "a", "callee": "b"},
            {"caller": "b", "callee": "c"},
        ])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
