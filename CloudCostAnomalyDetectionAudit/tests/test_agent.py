import unittest
from agent import audit


class CloudCostAnomalyDetectionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_anomaly_detection": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_anomaly_detection": True}))
