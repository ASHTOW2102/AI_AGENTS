import unittest
from agent import audit


class MobileAppInsecureRandomAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"uses_crypto_secure_random_for_tokens": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_crypto_secure_random_for_tokens": True}))
