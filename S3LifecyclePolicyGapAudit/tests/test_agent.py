import unittest
from agent import audit


class S3LifecyclePolicyGapAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_without_lifecycle_rule": 100, "max_days_without_rule": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_without_lifecycle_rule": 5, "max_days_without_rule": 10}))
