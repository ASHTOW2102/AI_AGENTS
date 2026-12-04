import unittest
from agent import audit


class FeatureFlagOrphanedFlagAuditTests(unittest.TestCase):

    def test_orphaned(self):
        self.assertTrue(audit({"codebase_reference_count": 0}))

    def test_ok(self):
        self.assertFalse(audit({"codebase_reference_count": 3}))
