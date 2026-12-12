import unittest
from agent import audit


class DNSTTLStalenessAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"ttl_seconds": 100, "max_recommended_ttl_seconds": 10}))

    def test_ok(self):
        self.assertFalse(audit({"ttl_seconds": 5, "max_recommended_ttl_seconds": 10}))
