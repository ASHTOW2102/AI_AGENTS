import unittest
from agent import audit


class ServiceMeshSidecarInjectionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_mesh_managed_namespace": True, "sidecar_injection_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_mesh_managed_namespace": True, "sidecar_injection_enabled": True}))
