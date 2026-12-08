import unittest
from agent import audit


class ServerlessAliasTrafficShiftingAuditTests(unittest.TestCase):

    def test_no_canary(self):
        self.assertTrue(audit({"traffic_shift_percentage": 100, "canary_period_completed": False}))

    def test_ok(self):
        self.assertFalse(audit({"traffic_shift_percentage": 100, "canary_period_completed": True}))
