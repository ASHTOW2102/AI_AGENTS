import unittest
from agent import audit


class ContainerSysctlOverrideAuditTests(unittest.TestCase):

    def test_unnamespaced(self):
        self.assertTrue(audit({"sysctl_overrides": True, "sysctls_namespaced": False}))

    def test_ok(self):
        self.assertFalse(audit({"sysctl_overrides": True, "sysctls_namespaced": True}))
