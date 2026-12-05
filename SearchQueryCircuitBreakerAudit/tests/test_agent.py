import unittest
from agent import audit


class SearchQueryCircuitBreakerAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"circuit_breaker_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"circuit_breaker_enabled": True}))
