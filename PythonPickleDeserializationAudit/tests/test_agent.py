import unittest
from agent import audit


class PythonPickleDeserializationAuditTests(unittest.TestCase):

    def test_pickle_on_network_input(self):
        self.assertTrue(audit({"uses_pickle_loads": True, "input_source": "network"}))

    def test_ok(self):
        self.assertFalse(audit({"uses_pickle_loads": True, "input_source": "internal_cache"}))
