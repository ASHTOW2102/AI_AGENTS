import unittest
from agent import audit


class SearchIndexAliasSwapAuditTests(unittest.TestCase):

    def test_unvalidated(self):
        self.assertTrue(audit({"document_count_validated_before_swap": False}))

    def test_ok(self):
        self.assertFalse(audit({"document_count_validated_before_swap": True}))
