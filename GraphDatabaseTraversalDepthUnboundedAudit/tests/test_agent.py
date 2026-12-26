import unittest

from agent import audit


class TestGraphDatabaseTraversalDepthUnboundedAudit(unittest.TestCase):
    def test_flags_cyclic_graph_no_limit(self):
        findings = audit([{"name": "q1", "has_depth_limit": False, "is_user_triggerable": True, "graph_can_have_cycles": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_depth_limit(self):
        findings = audit([{"name": "q1", "has_depth_limit": True, "is_user_triggerable": True, "graph_can_have_cycles": True}])
        self.assertEqual(findings, [])

    def test_medium_for_acyclic_graph_no_limit(self):
        findings = audit([{"name": "q1", "has_depth_limit": False, "is_user_triggerable": True, "graph_can_have_cycles": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
