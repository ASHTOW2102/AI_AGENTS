import unittest
from agent import audit


class DatabaseVacuumFreezeAgeAuditTests(unittest.TestCase):

    def test_near_wraparound(self):
        self.assertTrue(audit({"transaction_freeze_age": 1_800_000_000, "wraparound_limit": 2_000_000_000, "warning_ratio": 0.8}))

    def test_ok(self):
        self.assertFalse(audit({"transaction_freeze_age": 1000, "wraparound_limit": 2_000_000_000, "warning_ratio": 0.8}))
