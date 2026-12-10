import unittest
from agent import audit


class ChaosExperimentBlastRadiusAuditTests(unittest.TestCase):

    def test_unbounded_blast_radius(self):
        self.assertTrue(audit({"target_percentage": 100}))

    def test_ok(self):
        self.assertFalse(audit({"target_percentage": 5, "abort_conditions": ["error_rate > 1%"]}))
