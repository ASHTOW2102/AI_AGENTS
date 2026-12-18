import unittest

from agent import audit


class TestAsyncTaskExceptionSwallowedAudit(unittest.TestCase):
    def test_flags_fire_and_forget_failures(self):
        findings = audit([{"name": "t1", "exceptions_logged": False, "is_fire_and_forget": True, "failures_last_week": 5}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_logged(self):
        findings = audit([{"name": "t1", "exceptions_logged": True, "is_fire_and_forget": True, "failures_last_week": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_non_fire_and_forget(self):
        findings = audit([{"name": "t1", "exceptions_logged": False, "is_fire_and_forget": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
