import unittest
from agent import audit


class RobotSoftwareWatchdogAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"watchdog_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"watchdog_enabled": True}))
