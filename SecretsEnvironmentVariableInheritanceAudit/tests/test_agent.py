import unittest
from agent import audit


class SecretsEnvironmentVariableInheritanceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"spawns_child_processes": True, "child_inherits_full_env": True, "env_contains_secrets": True}))

    def test_ok(self):
        self.assertFalse(audit({"spawns_child_processes": True, "child_inherits_full_env": False, "env_contains_secrets": True}))
