import unittest
from agent import audit


class DatabaseBTreeFragmentationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"fragmentation_pct": 100, "max_acceptable_fragmentation_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"fragmentation_pct": 5, "max_acceptable_fragmentation_pct": 10}))
