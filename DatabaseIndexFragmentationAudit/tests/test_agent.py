import unittest
from agent import audit


class DatabaseIndexFragmentationAuditTests(unittest.TestCase):

    def test_fragmented(self):
        self.assertTrue(audit({"fragmentation_percentage": 40, "rebuild_threshold_percentage": 30}))

    def test_ok(self):
        self.assertFalse(audit({"fragmentation_percentage": 5, "rebuild_threshold_percentage": 30}))
