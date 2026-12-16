import unittest

from agent import audit


class TestGraphQLNestedQueryDepthGuardAudit(unittest.TestCase):
    def test_flags_public_endpoint_without_limits(self):
        findings = audit([{"name": "e1", "has_depth_limit": False, "has_complexity_limit": False, "is_public": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_depth_limit(self):
        findings = audit([{"name": "e1", "has_depth_limit": True, "is_public": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_endpoint(self):
        findings = audit([{"name": "e1", "has_depth_limit": False, "has_complexity_limit": False, "is_public": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
