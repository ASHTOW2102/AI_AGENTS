import unittest
from agent import audit


class DatabaseForeignKeyMissingIndexAuditTests(unittest.TestCase):

    def test_missing_index(self):
        self.assertTrue(audit({"has_index": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_index": True}))
