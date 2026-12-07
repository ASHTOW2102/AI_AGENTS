import unittest
from agent import audit


class CloudBillingAnomalyAlertAuditTests(unittest.TestCase):

    def test_spike_unalerted(self):
        self.assertTrue(audit({"today_spend_usd": 5000, "trailing_average_spend_usd": 500, "anomaly_ratio": 2.0, "billing_anomaly_alert_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"today_spend_usd": 600, "trailing_average_spend_usd": 500, "anomaly_ratio": 2.0, "billing_anomaly_alert_configured": False}))
