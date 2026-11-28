import unittest
from agent import audit


class JWTAlgConfusionWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"accepts_none_algorithm": True}))

    def test_ok(self):
        self.assertFalse(audit({"accepts_none_algorithm": False, "trusts_algorithm_from_token_header": False}))
