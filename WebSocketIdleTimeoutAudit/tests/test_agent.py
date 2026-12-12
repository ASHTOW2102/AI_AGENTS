import unittest
from agent import audit


class WebSocketIdleTimeoutAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"idle_seconds": 100, "max_idle_timeout_s": 10}))

    def test_ok(self):
        self.assertFalse(audit({"idle_seconds": 5, "max_idle_timeout_s": 10}))
