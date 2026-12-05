import unittest
from agent import audit


class ServerlessEnvVarSecretAuditTests(unittest.TestCase):

    def test_plaintext(self):
        self.assertTrue(audit({"env_vars_contain_secret": True, "uses_secrets_manager_reference": False}))

    def test_ok(self):
        self.assertFalse(audit({"env_vars_contain_secret": True, "uses_secrets_manager_reference": True}))
