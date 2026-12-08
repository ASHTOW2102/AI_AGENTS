import unittest
from agent import audit


class DatabaseColumnTypeMismatchAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"column_type": "varchar", "referenced_column_type": "bigint"}))

    def test_ok(self):
        self.assertFalse(audit({"column_type": "bigint", "referenced_column_type": "bigint"}))
