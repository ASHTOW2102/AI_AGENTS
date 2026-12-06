import unittest
from agent import audit


class DatabaseAutoincrementExhaustionAuditTests(unittest.TestCase):

    def test_near_exhaustion(self):
        self.assertTrue(audit({"current_value": 2_100_000_000, "type_max_value": 2_147_483_647, "warning_ratio": 0.9}))

    def test_ok(self):
        self.assertFalse(audit({"current_value": 1000, "type_max_value": 2_147_483_647, "warning_ratio": 0.9}))
