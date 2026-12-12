import unittest
from agent import audit


class CDNOriginFailoverLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"failover_latency_ms": 100, "max_failover_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"failover_latency_ms": 5, "max_failover_latency_ms": 10}))
