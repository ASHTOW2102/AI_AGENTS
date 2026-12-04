import unittest
from agent import audit


class ServerlessColdStartLatencyAuditTests(unittest.TestCase):

    def test_slow(self):
        self.assertTrue(audit({"cold_start_ms": 2000, "max_acceptable_cold_start_ms": 500}))

    def test_ok(self):
        self.assertFalse(audit({"cold_start_ms": 200, "max_acceptable_cold_start_ms": 500}))
