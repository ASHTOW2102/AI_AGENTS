import unittest
from agent import audit


class ServerlessConcurrencyThrottleAuditTests(unittest.TestCase):

    def test_no_concurrency_limit(self):
        self.assertTrue(audit({"reserved_concurrency": None, "calls_limited_downstream": True}))

    def test_ok(self):
        self.assertFalse(audit({"reserved_concurrency": 10, "calls_limited_downstream": True}))
