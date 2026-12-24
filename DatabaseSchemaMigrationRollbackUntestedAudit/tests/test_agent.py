import unittest

from agent import audit


class TestDatabaseSchemaMigrationRollbackUntestedAudit(unittest.TestCase):
    def test_flags_destructive_untested_rollback(self):
        findings = audit([{"name": "m1", "rollback_tested": False, "is_destructive": True, "applied_to_production": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_tested(self):
        findings = audit([{"name": "m1", "rollback_tested": True, "is_destructive": True, "applied_to_production": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nondestructive_untested(self):
        findings = audit([{"name": "m1", "rollback_tested": False, "is_destructive": False, "applied_to_production": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_outside_production(self):
        findings = audit([{"name": "m1", "rollback_tested": False, "is_destructive": True, "applied_to_production": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
