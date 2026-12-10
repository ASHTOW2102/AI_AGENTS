import unittest
from agent import audit


class ArtifactRegistryUnsignedImageAuditTests(unittest.TestCase):

    def test_unsigned_prod(self):
        self.assertTrue(audit({"signature_verified": False, "deployment_target": "production"}))

    def test_ok(self):
        self.assertFalse(audit({"signature_verified": True, "signed_at_build": True, "deployment_target": "production"}))
