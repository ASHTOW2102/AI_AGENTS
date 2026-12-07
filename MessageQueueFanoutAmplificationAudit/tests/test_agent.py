import unittest
from agent import audit


class MessageQueueFanoutAmplificationAuditTests(unittest.TestCase):

    def test_excessive_fanout(self):
        self.assertTrue(audit({"subscriber_count": 500, "max_recommended_subscribers": 100}))

    def test_ok(self):
        self.assertFalse(audit({"subscriber_count": 10, "max_recommended_subscribers": 100}))
