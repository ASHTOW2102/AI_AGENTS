import unittest
from agent import audit


class APIVersionSunsetNotificationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_sunset": True, "notifies_clients_before_sunset": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_sunset": True, "notifies_clients_before_sunset": True}))
