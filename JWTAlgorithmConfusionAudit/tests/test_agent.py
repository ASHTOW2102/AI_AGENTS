import unittest
from agent import audit


class JWTAlgorithmConfusionAuditTests(unittest.TestCase):

    def test_none_allowed(self):
        self.assertTrue(audit({"allowed_algorithms": ["HS256", "none"]}))

    def test_ok(self):
        self.assertFalse(audit({"allowed_algorithms": ["RS256"], "algorithm_from_token_header": False}))
