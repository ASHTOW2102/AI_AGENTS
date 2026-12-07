import unittest
from agent import audit


class MobileAppWebViewJSInterfaceAuditTests(unittest.TestCase):

    def test_exposed(self):
        self.assertTrue(audit({"exposes_js_interface": True, "loads_untrusted_content": True}))

    def test_ok(self):
        self.assertFalse(audit({"exposes_js_interface": True, "loads_untrusted_content": False}))
