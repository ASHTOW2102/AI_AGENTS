import unittest
from agent import audit


class XXEParserWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"external_entity_expansion_enabled": True}))

    def test_ok(self):
        self.assertFalse(audit({"external_entity_expansion_enabled": False}))
