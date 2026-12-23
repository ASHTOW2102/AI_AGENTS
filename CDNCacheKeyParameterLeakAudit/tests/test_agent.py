import unittest

from agent import audit


class TestCDNCacheKeyParameterLeakAudit(unittest.TestCase):
    def test_flags_personalized_without_auth_key(self):
        findings = audit([{"path": "/me", "response_is_personalized": True, "cache_key_includes_auth_param": False, "is_cached_at_cdn": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_keyed_by_auth(self):
        findings = audit([{"path": "/me", "response_is_personalized": True, "cache_key_includes_auth_param": True, "is_cached_at_cdn": True}])
        self.assertEqual(findings, [])

    def test_no_finding_when_not_cached(self):
        findings = audit([{"path": "/me", "response_is_personalized": True, "cache_key_includes_auth_param": False, "is_cached_at_cdn": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
