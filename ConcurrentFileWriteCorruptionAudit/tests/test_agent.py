import unittest

from agent import audit


class TestConcurrentFileWriteCorruptionAudit(unittest.TestCase):
    def test_flags_concurrent_writers(self):
        findings = audit([{"name": "p1", "uses_atomic_rename": False, "multiple_writers_possible": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_atomic_rename(self):
        findings = audit([{"name": "p1", "uses_atomic_rename": True, "multiple_writers_possible": True}])
        self.assertEqual(findings, [])

    def test_low_for_single_writer(self):
        findings = audit([{"name": "p1", "uses_atomic_rename": False, "multiple_writers_possible": False}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
