import unittest
from agent import audit


class CICDArtifactIntegrityAuditTests(unittest.TestCase):

    def test_no_checksum(self):
        self.assertTrue(audit({"verifies_artifact_checksum": False}))

    def test_ok(self):
        self.assertFalse(audit({"verifies_artifact_checksum": True, "artifact_storage": "private"}))
