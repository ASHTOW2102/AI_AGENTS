import unittest
from agent import audit


class WebAppWebSocketOriginValidationAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"validates_origin_header": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_origin_header": True}))
