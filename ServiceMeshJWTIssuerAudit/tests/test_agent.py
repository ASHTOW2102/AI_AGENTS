import unittest
from agent import audit


class ServiceMeshJWTIssuerAuditTests(unittest.TestCase):

    def test_untrusted(self):
        self.assertTrue(audit({"token_issuer": "https://evil.example.com", "trusted_issuers": ["https://auth.example.com"]}))

    def test_ok(self):
        self.assertFalse(audit({"token_issuer": "https://auth.example.com", "trusted_issuers": ["https://auth.example.com"]}))
