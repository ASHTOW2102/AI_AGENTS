import unittest
from agent import audit


class KubernetesClusterAutoscalerAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"cluster_autoscaler_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"cluster_autoscaler_enabled": True}))
