import unittest
from agent import audit


class HelmChartDefaultCredentialsAuditTests(unittest.TestCase):

    def test_default_password(self):
        self.assertTrue(audit({"default_values": {"password": "admin123"}}))

    def test_ok(self):
        self.assertFalse(audit({"default_values": {"password": ""}}))
