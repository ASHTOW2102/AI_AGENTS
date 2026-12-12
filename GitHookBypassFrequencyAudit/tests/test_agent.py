import unittest
from agent import audit


class GitHookBypassFrequencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"bypass_count_last_week": 100, "max_acceptable_bypasses": 10}))

    def test_ok(self):
        self.assertFalse(audit({"bypass_count_last_week": 5, "max_acceptable_bypasses": 10}))
