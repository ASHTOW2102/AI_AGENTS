import unittest
from agent import audit


class WebAppPostMessageOriginAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"validates_event_origin": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_event_origin": True}))
