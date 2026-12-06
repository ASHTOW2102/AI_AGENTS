import unittest
from agent import audit


class APIRequestCoalescingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"is_high_traffic_read": True, "request_coalescing_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_high_traffic_read": True, "request_coalescing_enabled": True}))
