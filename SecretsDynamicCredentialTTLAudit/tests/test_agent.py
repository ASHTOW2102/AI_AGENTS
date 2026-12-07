import unittest
from agent import audit


class SecretsDynamicCredentialTTLAuditTests(unittest.TestCase):

    def test_too_long(self):
        self.assertTrue(audit({"ttl_seconds": 86400, "max_recommended_ttl_seconds": 3600}))

    def test_ok(self):
        self.assertFalse(audit({"ttl_seconds": 900, "max_recommended_ttl_seconds": 3600}))
