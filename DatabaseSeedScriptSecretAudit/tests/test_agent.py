import unittest

from agent import audit


class TestDatabaseSeedScriptSecretAudit(unittest.TestCase):
    def test_flags_production_seed_with_real_key(self):
        findings = audit([{"path": "seed.sql", "content": "INSERT INTO keys VALUES ('sk_live_abc123')", "runs_in_production": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_placeholder(self):
        findings = audit([{"path": "seed.sql", "content": "INSERT INTO keys VALUES ('fake-test-key')", "runs_in_production": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonproduction_seed(self):
        findings = audit([{"path": "seed.sql", "content": "INSERT INTO keys VALUES ('AKIAABCDEFGHIJKLMNOP')", "runs_in_production": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
