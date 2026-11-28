import unittest
from agent import audit


class RetryStormGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"retries_on_failure": True, "uses_jittered_backoff": False}))

    def test_ok(self):
        self.assertFalse(audit({"retries_on_failure": True, "uses_jittered_backoff": True}))
