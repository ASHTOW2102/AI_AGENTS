import unittest
from agent import audit


class DatabaseTableBloatAuditTests(unittest.TestCase):

    def test_bloated(self):
        self.assertTrue(audit({"dead_row_ratio": 0.5, "bloat_threshold_ratio": 0.2}))

    def test_ok(self):
        self.assertFalse(audit({"dead_row_ratio": 0.05, "bloat_threshold_ratio": 0.2}))
