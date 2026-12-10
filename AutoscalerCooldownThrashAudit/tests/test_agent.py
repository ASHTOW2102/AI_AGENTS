import unittest
from agent import audit


class AutoscalerCooldownThrashAuditTests(unittest.TestCase):

    def test_short_cooldown(self):
        self.assertTrue(audit({"scale_out_cooldown_seconds": 10}))

    def test_ok(self):
        self.assertFalse(audit({"scale_out_cooldown_seconds": 300, "scale_in_cooldown_seconds": 600}))
