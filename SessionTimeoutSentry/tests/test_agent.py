import unittest
from agent import audit


class SessionTimeoutSentryTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_idle_timeout": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_idle_timeout": True, "idle_timeout_minutes": 30}))
