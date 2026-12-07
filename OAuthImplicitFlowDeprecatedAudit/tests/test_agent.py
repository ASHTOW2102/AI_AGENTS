import unittest
from agent import audit


class OAuthImplicitFlowDeprecatedAuditTests(unittest.TestCase):

    def test_implicit(self):
        self.assertTrue(audit({"grant_type": "implicit"}))

    def test_ok(self):
        self.assertFalse(audit({"grant_type": "authorization_code"}))
