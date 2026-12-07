import unittest
from agent import audit


class MobileAppExportedComponentAuditTests(unittest.TestCase):

    def test_unprotected(self):
        self.assertTrue(audit({"exported": True, "permission_required": False}))

    def test_ok(self):
        self.assertFalse(audit({"exported": True, "permission_required": True}))
