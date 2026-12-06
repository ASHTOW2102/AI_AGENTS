import unittest
from agent import audit


class DatabasePartitionKeySkewAuditTests(unittest.TestCase):

    def test_skewed(self):
        self.assertTrue(audit({"row_count": 500_000, "average_partition_row_count": 50_000, "max_skew_ratio": 2.0}))

    def test_ok(self):
        self.assertFalse(audit({"row_count": 60_000, "average_partition_row_count": 50_000, "max_skew_ratio": 2.0}))
