import unittest
from agent import audit


class ServerlessColdStartConcurrencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"concurrent_cold_starts": 100, "max_concurrent_cold_starts": 10}))

    def test_ok(self):
        self.assertFalse(audit({"concurrent_cold_starts": 5, "max_concurrent_cold_starts": 10}))
