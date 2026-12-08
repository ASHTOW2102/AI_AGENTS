import unittest
from agent import audit


class SecretsTemplateInjectionAuditTests(unittest.TestCase):

    def test_shared_engine(self):
        self.assertTrue(audit({"renders_user_controlled_input": True, "shares_engine_with_secret_injection": True}))

    def test_ok(self):
        self.assertFalse(audit({"renders_user_controlled_input": True, "shares_engine_with_secret_injection": False}))
