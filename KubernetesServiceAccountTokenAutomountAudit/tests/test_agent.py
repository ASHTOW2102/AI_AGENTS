import unittest
from agent import audit


class KubernetesServiceAccountTokenAutomountAuditTests(unittest.TestCase):

    def test_unnecessary(self):
        self.assertTrue(audit({"automount_service_account_token": True, "calls_kubernetes_api": False}))

    def test_ok(self):
        self.assertFalse(audit({"automount_service_account_token": True, "calls_kubernetes_api": True}))
