import unittest
from agent import audit


class RobotLocalizationConfidenceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"confidence_score": 0.3, "min_required_confidence": 0.7, "acts_on_low_confidence": False}))

    def test_ok(self):
        self.assertFalse(audit({"confidence_score": 0.3, "min_required_confidence": 0.7, "acts_on_low_confidence": True}))
