import unittest
from agent import audit


class TeleoperationLatencyAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"round_trip_latency_ms": 400, "max_safe_latency_ms": 150, "has_predictive_display": False}))

    def test_ok(self):
        self.assertFalse(audit({"round_trip_latency_ms": 400, "max_safe_latency_ms": 150, "has_predictive_display": True}))
