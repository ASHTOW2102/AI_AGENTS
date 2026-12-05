import unittest
from agent import audit


class KubernetesHPAThrashingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"stabilization_window_seconds": 0}))

    def test_ok(self):
        self.assertFalse(audit({"stabilization_window_seconds": 300}))
