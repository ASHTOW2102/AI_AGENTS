import unittest
from agent import audit


class ContainerRootfsWritableAuditTests(unittest.TestCase):

    def test_writable(self):
        self.assertTrue(audit({"read_only_root_filesystem": False}))

    def test_ok(self):
        self.assertFalse(audit({"read_only_root_filesystem": True}))
