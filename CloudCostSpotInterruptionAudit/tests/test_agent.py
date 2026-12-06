import unittest
from agent import audit


class CloudCostSpotInterruptionAuditTests(unittest.TestCase):

    def test_missing_handler(self):
        self.assertTrue(audit({"runs_on_spot_instances": True, "interruption_handler_registered": False}))

    def test_ok(self):
        self.assertFalse(audit({"runs_on_spot_instances": True, "interruption_handler_registered": True}))
