import unittest
from agent import audit


class PathTraversalScoutTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"builds_path_from_user_input": True, "normalizes_and_validates_path": False}))

    def test_ok(self):
        self.assertFalse(audit({"builds_path_from_user_input": True, "normalizes_and_validates_path": True}))
