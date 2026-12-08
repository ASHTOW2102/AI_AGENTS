import unittest
from agent import audit


class KubernetesEphemeralVolumeQuotaAuditTests(unittest.TestCase):

    def test_unlimited(self):
        self.assertTrue(audit({"uses_ephemeral_storage": True, "ephemeral_storage_limit_set": False}))

    def test_ok(self):
        self.assertFalse(audit({"uses_ephemeral_storage": True, "ephemeral_storage_limit_set": True}))
