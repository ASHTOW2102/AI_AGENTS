import unittest
from agent import audit


class ContainerImageBaseEOLAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"base_image_eol_date_passed": True}))

    def test_ok(self):
        self.assertFalse(audit({"base_image_eol_date_passed": False}))
