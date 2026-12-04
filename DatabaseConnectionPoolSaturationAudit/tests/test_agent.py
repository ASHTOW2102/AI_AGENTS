import unittest
from agent import audit


class DatabaseConnectionPoolSaturationAuditTests(unittest.TestCase):

    def test_saturated(self):
        self.assertTrue(audit({"active_connections": 95, "max_connections": 100, "saturation_warning_ratio": 0.9}))

    def test_ok(self):
        self.assertFalse(audit({"active_connections": 20, "max_connections": 100, "saturation_warning_ratio": 0.9}))
