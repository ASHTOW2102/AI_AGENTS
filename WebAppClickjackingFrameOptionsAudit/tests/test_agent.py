import unittest
from agent import audit


class WebAppClickjackingFrameOptionsAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"x_frame_options_or_csp_frame_ancestors_set": False}))

    def test_ok(self):
        self.assertFalse(audit({"x_frame_options_or_csp_frame_ancestors_set": True}))
