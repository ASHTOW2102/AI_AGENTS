import unittest
from agent import audit


class SensorFusionTimestampSyncAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"max_sensor_timestamp_skew_ms": 100, "max_allowed_skew_ms": 20}))

    def test_ok(self):
        self.assertFalse(audit({"max_sensor_timestamp_skew_ms": 5, "max_allowed_skew_ms": 20}))
