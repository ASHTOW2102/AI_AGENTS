import unittest
from agent import audit


class OAuthImplicitFlowAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_implicit_flow": True}))

    def test_ok(self):
        self.assertFalse(audit({"uses_implicit_flow": False}))
