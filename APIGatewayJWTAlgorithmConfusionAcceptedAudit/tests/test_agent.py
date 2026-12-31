import unittest

from agent import audit


class TestAPIGatewayJWTAlgorithmConfusionAcceptedAudit(unittest.TestCase):
    def test_published_key_auth_path_is_high(self):
        findings = audit([{
            "service_name": "auth-gateway",
            "accepted_jwt_algorithms": ["RS256", "HS256"],
            "public_key_is_published": True,
            "protects_authentication": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_single_family(self):
        findings = audit([{
            "service_name": "auth-gateway",
            "accepted_jwt_algorithms": ["RS256"],
            "public_key_is_published": True,
            "protects_authentication": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
