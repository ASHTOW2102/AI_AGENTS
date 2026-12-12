import unittest
from agent import audit


class CachePoisoningHeaderCountAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"unkeyed_header_count": 100, "max_safe_unkeyed_headers": 10}))

    def test_ok(self):
        self.assertFalse(audit({"unkeyed_header_count": 5, "max_safe_unkeyed_headers": 10}))
