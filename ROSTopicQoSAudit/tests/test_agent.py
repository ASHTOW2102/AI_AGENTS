import unittest
from agent import audit


class ROSTopicQoSAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_safety_critical": True, "qos_reliability": "best_effort"}))

    def test_ok(self):
        self.assertFalse(audit({"is_safety_critical": True, "qos_reliability": "reliable"}))
