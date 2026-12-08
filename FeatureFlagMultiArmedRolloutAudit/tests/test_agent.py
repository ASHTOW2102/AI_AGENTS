import unittest
from agent import audit


class FeatureFlagMultiArmedRolloutAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"has_multiple_variants": True, "significance_threshold_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_multiple_variants": True, "significance_threshold_configured": True}))
