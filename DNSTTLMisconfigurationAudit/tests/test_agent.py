import unittest
from agent import audit


class DNSTTLMisconfigurationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"supports_fast_failover": True, "ttl_seconds": 3600}))

    def test_ok(self):
        self.assertFalse(audit({"supports_fast_failover": True, "ttl_seconds": 60}))
