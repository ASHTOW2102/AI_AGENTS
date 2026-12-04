import unittest
from agent import audit


class WebAppClickjackingFrameAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"headers": {}}))

    def test_ok(self):
        self.assertFalse(audit({"headers": {"x-frame-options": "DENY"}}))
