import unittest
from agent import audit


class AndroidManifestExportedComponentAuditTests(unittest.TestCase):

    def test_exposed_component(self):
        self.assertTrue(audit({"name": "MyActivity", "exported": True, "has_intent_filter": False, "permission_required": False}))

    def test_ok(self):
        self.assertFalse(audit({"name": "MyActivity", "exported": True, "permission_required": True}))
