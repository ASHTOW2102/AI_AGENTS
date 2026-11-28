import unittest
from agent import audit


class DeserializationGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"deserializes_untrusted_input": True, "uses_safe_deserializer": False}))

    def test_ok(self):
        self.assertFalse(audit({"deserializes_untrusted_input": True, "uses_safe_deserializer": True}))
