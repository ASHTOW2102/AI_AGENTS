import unittest
from agent import audit


class QueueConsumerStarvationAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"idle_consumer_count": 100, "max_acceptable_idle_consumers": 10}))

    def test_ok(self):
        self.assertFalse(audit({"idle_consumer_count": 5, "max_acceptable_idle_consumers": 10}))
