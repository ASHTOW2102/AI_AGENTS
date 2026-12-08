import unittest
from agent import audit


class APIEndpointVersionDeprecationNoticeAuditTests(unittest.TestCase):

    def test_missing_notice(self):
        self.assertTrue(audit({"is_past_sunset_date": True, "returns_deprecation_header": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_past_sunset_date": True, "returns_deprecation_header": True}))
