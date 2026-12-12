import unittest
from agent import audit


class HelmReleaseRollbackHistoryAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"stored_revisions": 100, "min_required_revisions": 10}))

    def test_ok(self):
        self.assertFalse(audit({"stored_revisions": 5, "min_required_revisions": 10}))
