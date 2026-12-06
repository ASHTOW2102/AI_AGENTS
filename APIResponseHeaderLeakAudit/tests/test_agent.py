import unittest
from agent import audit


class APIResponseHeaderLeakAuditTests(unittest.TestCase):

    def test_leaked(self):
        self.assertTrue(audit({"headers": {"x-powered-by": "Express"}}))

    def test_ok(self):
        self.assertFalse(audit({"headers": {"content-type": "application/json"}}))
