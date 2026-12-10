import unittest
from agent import audit


class EnvoyCircuitBreakerThresholdAuditTests(unittest.TestCase):

    def test_no_circuit_breaker(self):
        self.assertTrue(audit({}))

    def test_ok(self):
        self.assertFalse(audit({"max_connections": 100, "max_retries": 3}))
