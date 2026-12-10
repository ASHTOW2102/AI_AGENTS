import unittest
from agent import audit


class GraphDatabaseUnboundedTraversalAuditTests(unittest.TestCase):

    def test_unbounded_traversal(self):
        self.assertTrue(audit({"variable_length_path": True, "max_depth": None}))

    def test_ok(self):
        self.assertFalse(audit({"variable_length_path": True, "max_depth": 3}))
