import unittest
from agent import audit


class SecretsHardcodedInCIConfigAuditTests(unittest.TestCase):

    def test_hardcoded(self):
        self.assertTrue(audit({"contains_hardcoded_secret": True}))

    def test_ok(self):
        self.assertFalse(audit({"contains_hardcoded_secret": False}))
