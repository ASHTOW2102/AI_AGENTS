import unittest
from agent import audit


class ServiceMeshMTLSStrictModeAuditTests(unittest.TestCase):

    def test_permissive(self):
        self.assertTrue(audit({"mtls_mode": "permissive"}))

    def test_ok(self):
        self.assertFalse(audit({"mtls_mode": "strict"}))
