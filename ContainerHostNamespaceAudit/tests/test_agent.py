import unittest
from agent import audit


class ContainerHostNamespaceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"shares_host_pid_namespace": True, "shares_host_network_namespace": False}))

    def test_ok(self):
        self.assertFalse(audit({"shares_host_pid_namespace": False, "shares_host_network_namespace": False}))
