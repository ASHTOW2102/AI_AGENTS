import unittest
from agent import audit


class ServerlessReservedConcurrencyAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"is_critical_path": True, "reserved_concurrency_limit": 0}))

    def test_ok(self):
        self.assertFalse(audit({"is_critical_path": True, "reserved_concurrency_limit": 20}))
