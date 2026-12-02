import unittest
from agent import audit


class DatabaseSchemaMigrationRollbackAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_destructive": True, "has_rollback_script": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_destructive": True, "has_rollback_script": True}))
