import unittest
from agent import audit


class ContainerReadOnlyRootFsAuditTests(unittest.TestCase):

    def test_unneeded_write(self):
        self.assertTrue(audit({"read_only_root_fs": False, "requires_root_write": False}))

    def test_ok(self):
        self.assertFalse(audit({"read_only_root_fs": True, "requires_root_write": False, "needs_tmp_writes": False}))
