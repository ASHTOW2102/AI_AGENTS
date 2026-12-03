import unittest
from agent import audit


class DatabaseAutovacuumThresholdAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"dead_tuple_percentage": 40, "autovacuum_threshold_percentage": 20}))

    def test_ok(self):
        self.assertFalse(audit({"dead_tuple_percentage": 5, "autovacuum_threshold_percentage": 20}))
