import unittest
from agent import audit


class FeatureFlagPercentageRoundingAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"rule_percentages": [30, 30, 30]}))

    def test_ok(self):
        self.assertFalse(audit({"rule_percentages": [50, 50]}))
