import unittest
from agent import audit


class ContainerDistrolessBaseImageAuditTests(unittest.TestCase):

    def test_full_os(self):
        self.assertTrue(audit({"is_production_image": True, "includes_shell_and_package_manager": True}))

    def test_ok(self):
        self.assertFalse(audit({"is_production_image": True, "includes_shell_and_package_manager": False}))
