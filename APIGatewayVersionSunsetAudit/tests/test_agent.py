import unittest
from agent import audit


class APIGatewayVersionSunsetAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_since_sunset_notice": 100, "min_sunset_notice_days": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_since_sunset_notice": 5, "min_sunset_notice_days": 10}))
