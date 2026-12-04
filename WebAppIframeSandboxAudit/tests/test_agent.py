import unittest
from agent import audit


class WebAppIframeSandboxAuditTests(unittest.TestCase):

    def test_missing_sandbox(self):
        self.assertTrue(audit({"embeds_untrusted_content": True, "sandbox_attribute_set": False}))

    def test_ok(self):
        self.assertFalse(audit({"embeds_untrusted_content": True, "sandbox_attribute_set": True}))
