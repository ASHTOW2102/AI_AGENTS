import unittest

from agent import audit


class TestGraphQLQueryComplexityUnboundedAudit(unittest.TestCase):
    def test_public_no_limits_is_high(self):
        findings = audit([{
            "endpoint_name": "public-api-graphql",
            "has_complexity_limit": False,
            "has_depth_limit": False,
            "is_publicly_accessible": True,
            "max_observed_query_depth": 12,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_both_limits_set(self):
        findings = audit([{
            "endpoint_name": "public-api-graphql",
            "has_complexity_limit": True,
            "has_depth_limit": True,
            "is_publicly_accessible": True,
            "max_observed_query_depth": 12,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
