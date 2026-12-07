import unittest
from agent import audit


class ServerlessColdStartConcurrencyBurstAuditTests(unittest.TestCase):

    def test_throttled(self):
        self.assertTrue(audit({"peak_concurrent_invocations": 500, "burst_concurrency_limit": 100}))

    def test_ok(self):
        self.assertFalse(audit({"peak_concurrent_invocations": 50, "burst_concurrency_limit": 100}))
