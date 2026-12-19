import unittest

from agent import audit


class TestDistributedTraceContextDropAudit(unittest.TestCase):
    def test_flags_async_boundary_drop(self):
        findings = audit([{"name": "h1", "propagates_trace_context": False, "is_async_boundary": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_propagated(self):
        findings = audit([{"name": "h1", "propagates_trace_context": True, "is_async_boundary": True}])
        self.assertEqual(findings, [])

    def test_low_for_sync_hop_drop(self):
        findings = audit([{"name": "h1", "propagates_trace_context": False, "is_async_boundary": False}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
