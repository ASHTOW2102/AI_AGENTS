import unittest
from agent import audit


class RabbitMQQueueMirroringAuditTests(unittest.TestCase):

    def test_unmirrored_classic(self):
        self.assertTrue(audit({"cluster_size": 3, "queue_type": "classic", "mirrored": False}))

    def test_ok(self):
        self.assertFalse(audit({"cluster_size": 3, "queue_type": "quorum"}))
