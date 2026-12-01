import unittest
from agent import audit


class ServerlessDeadCodeAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"invocation_count_last_90_days": 0}))

    def test_ok(self):
        self.assertFalse(audit({"invocation_count_last_90_days": 42}))
