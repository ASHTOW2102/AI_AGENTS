import unittest
from agent import audit


class TLSCipherSuiteWeakAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"weak_cipher_count": 100, "max_allowed_weak_ciphers": 10}))

    def test_ok(self):
        self.assertFalse(audit({"weak_cipher_count": 5, "max_allowed_weak_ciphers": 10}))
