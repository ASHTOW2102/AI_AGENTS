import unittest
from agent import audit


class ServiceMeshShadowTrafficAuditTests(unittest.TestCase):

    def test_unsanitized(self):
        self.assertTrue(audit({"mirrors_production_traffic": True, "destination_is_non_production": True, "payload_sanitized": False}))

    def test_ok(self):
        self.assertFalse(audit({"mirrors_production_traffic": True, "destination_is_non_production": True, "payload_sanitized": True}))
