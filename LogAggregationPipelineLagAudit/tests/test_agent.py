import unittest
from agent import audit


class LogAggregationPipelineLagAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"lag_seconds": 100, "max_acceptable_lag_seconds": 10}))

    def test_ok(self):
        self.assertFalse(audit({"lag_seconds": 5, "max_acceptable_lag_seconds": 10}))
