import unittest
from agent import audit


class SecretsVaultLeaseExpiryAuditTests(unittest.TestCase):

    def test_expired(self):
        self.assertTrue(audit({"age_seconds": 7200, "ttl_seconds": 3600, "renewed": False}))

    def test_ok(self):
        self.assertFalse(audit({"age_seconds": 1000, "ttl_seconds": 3600, "renewed": False}))
