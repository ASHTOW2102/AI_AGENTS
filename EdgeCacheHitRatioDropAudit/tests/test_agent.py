import unittest
from agent import audit


class EdgeCacheHitRatioDropAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"hit_ratio_drop_pct": 100, "max_acceptable_drop_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"hit_ratio_drop_pct": 5, "max_acceptable_drop_pct": 10}))
