import unittest
from agent import audit


class APIRequestBodySizeLimitAuditTests(unittest.TestCase):

    def test_unbounded(self):
        self.assertTrue(audit({"max_body_size_bytes": 0}))

    def test_ok(self):
        self.assertFalse(audit({"max_body_size_bytes": 1_048_576}))
