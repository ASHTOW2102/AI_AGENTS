import unittest
from agent import audit


class SLAMLoopClosureDriftAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"accumulated_drift_m": 2.5, "max_acceptable_drift_m": 0.5}))

    def test_ok(self):
        self.assertFalse(audit({"accumulated_drift_m": 0.1, "max_acceptable_drift_m": 0.5}))
