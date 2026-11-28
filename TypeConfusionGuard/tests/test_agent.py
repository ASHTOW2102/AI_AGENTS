import unittest
from agent import audit


class TypeConfusionGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"validates_field_types_strictly": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_field_types_strictly": True}))
