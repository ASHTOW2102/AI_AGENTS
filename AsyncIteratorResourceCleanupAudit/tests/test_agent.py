import unittest

from agent import audit


class TestAsyncIteratorResourceCleanupAudit(unittest.TestCase):
    def test_flags_missing_cleanup(self):
        findings = audit([{"name": "i1", "holds_open_resource": True, "uses_try_finally_cleanup": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_cleanup(self):
        findings = audit([{"name": "i1", "holds_open_resource": True, "uses_try_finally_cleanup": True}])
        self.assertEqual(findings, [])

    def test_no_finding_without_resource(self):
        findings = audit([{"name": "i1", "holds_open_resource": False, "uses_try_finally_cleanup": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
