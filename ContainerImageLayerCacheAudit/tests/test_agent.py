import unittest
from agent import audit


class ContainerImageLayerCacheAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"copies_full_source_before_dependency_install": True}))

    def test_ok(self):
        self.assertFalse(audit({"copies_full_source_before_dependency_install": False}))
