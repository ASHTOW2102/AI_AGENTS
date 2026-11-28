import unittest
from agent import audit


class RateLimitHeaderLeakWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"rate_limit_headers_expose_backend_identifier": True}))

    def test_ok(self):
        self.assertFalse(audit({"rate_limit_headers_expose_backend_identifier": False}))
