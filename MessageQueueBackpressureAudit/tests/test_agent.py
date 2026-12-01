import unittest
from agent import audit


class MessageQueueBackpressureAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"producer_throughput_per_sec": 500, "consumer_throughput_per_sec": 100, "has_backpressure_mechanism": False}))

    def test_ok(self):
        self.assertFalse(audit({"producer_throughput_per_sec": 500, "consumer_throughput_per_sec": 100, "has_backpressure_mechanism": True}))
