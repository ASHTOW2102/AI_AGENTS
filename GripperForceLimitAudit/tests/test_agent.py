import unittest
from agent import audit


class GripperForceLimitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"commanded_force_n": 50, "max_safe_force_n": 20, "handles_fragile_objects": True}))

    def test_ok(self):
        self.assertFalse(audit({"commanded_force_n": 10, "max_safe_force_n": 20, "handles_fragile_objects": True}))
