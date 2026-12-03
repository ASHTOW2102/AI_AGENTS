import unittest
from agent import audit


class OAuthStateParameterAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_authorization_code_flow": True, "validates_state_parameter": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_authorization_code_flow": True, "validates_state_parameter": True}))
