import unittest
from agent import audit


class RobotFirmwareOTARollbackAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"supports_rollback_on_failed_update": False}))

    def test_ok(self):
        self.assertFalse(audit({"supports_rollback_on_failed_update": True}))
