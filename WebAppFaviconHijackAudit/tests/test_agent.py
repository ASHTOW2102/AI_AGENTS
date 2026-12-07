import unittest
from agent import audit


class WebAppFaviconHijackAuditTests(unittest.TestCase):

    def test_third_party(self):
        self.assertTrue(audit({"is_favicon": True, "served_from_third_party_origin": True}))

    def test_ok(self):
        self.assertFalse(audit({"is_favicon": True, "served_from_third_party_origin": False}))
