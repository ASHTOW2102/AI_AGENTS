import unittest
from agent import audit


class KafkaConsumerLagThresholdAuditTests(unittest.TestCase):

    def test_lag(self):
        self.assertTrue(audit({"lag": 500, "lag_threshold": 100}))

    def test_ok(self):
        self.assertFalse(audit({"lag": 10, "lag_threshold": 100, "rebalance_enabled": True}))
