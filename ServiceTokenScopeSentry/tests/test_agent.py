import unittest
from agent import audit


class ServiceTokenScopeSentryTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_audience_restriction": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_audience_restriction": True}))
