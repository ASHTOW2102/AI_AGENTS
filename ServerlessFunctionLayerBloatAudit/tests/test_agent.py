import unittest
from agent import audit


class ServerlessFunctionLayerBloatAuditTests(unittest.TestCase):

    def test_bloated(self):
        self.assertTrue(audit({"layer_size_mb": 200, "max_recommended_layer_size_mb": 50}))

    def test_ok(self):
        self.assertFalse(audit({"layer_size_mb": 10, "max_recommended_layer_size_mb": 50}))
