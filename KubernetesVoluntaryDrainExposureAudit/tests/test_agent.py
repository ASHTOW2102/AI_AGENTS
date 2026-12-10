import unittest
from agent import audit


class KubernetesVoluntaryDrainExposureAuditTests(unittest.TestCase):

    def test_missing_pdb(self):
        self.assertTrue(audit({"replicas": 3, "pdb_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"replicas": 3, "pdb_configured": True, "pdb_min_available": 1}))
