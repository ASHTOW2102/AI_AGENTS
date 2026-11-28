import unittest
from agent import audit


class FileUploadTypeGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"validates_content_type_allowlist": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_content_type_allowlist": True}))
