import unittest
from agent import audit


class EdgeFunctionColdPathSecretAuditTests(unittest.TestCase):

    def test_uncached_secret_fetch(self):
        self.assertTrue(audit({"fetches_secret_per_invocation": True, "secret_caching_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"fetches_secret_per_invocation": True, "secret_caching_enabled": True}))
