import unittest
from agent import audit


class ContainerImageLayerCountAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"layer_count": 100, "max_recommended_layers": 10}))

    def test_ok(self):
        self.assertFalse(audit({"layer_count": 5, "max_recommended_layers": 10}))
