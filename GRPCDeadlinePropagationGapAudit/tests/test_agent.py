import unittest

from agent import audit


class TestGRPCDeadlinePropagationGapAudit(unittest.TestCase):
    def test_flags_critical_multihop_no_propagation(self):
        findings = audit([{"name": "c1", "propagates_deadline": False, "hop_count": 4, "is_critical_path": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_propagated(self):
        findings = audit([{"name": "c1", "propagates_deadline": True, "hop_count": 4, "is_critical_path": True}])
        self.assertEqual(findings, [])

    def test_medium_for_noncritical_multihop(self):
        findings = audit([{"name": "c1", "propagates_deadline": False, "hop_count": 4, "is_critical_path": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_shallow_chain(self):
        findings = audit([{"name": "c1", "propagates_deadline": False, "hop_count": 1, "is_critical_path": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
