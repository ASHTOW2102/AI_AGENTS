import unittest
from agent import audit


class KubernetesNamespaceQuotaAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_resource_quota": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_resource_quota": True}))
