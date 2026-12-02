import unittest
from agent import audit


class APIGatewayCachePoisoningAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"cache_key_includes_host_header": True, "validates_host_header": False}))

    def test_ok(self):
        self.assertFalse(audit({"cache_key_includes_host_header": True, "validates_host_header": True}))
