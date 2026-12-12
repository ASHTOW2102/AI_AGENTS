import unittest
from agent import audit


class KafkaTopicRetentionMismatchAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"retention_hours": 100, "required_retention_hours": 10}))

    def test_ok(self):
        self.assertFalse(audit({"retention_hours": 5, "required_retention_hours": 10}))
