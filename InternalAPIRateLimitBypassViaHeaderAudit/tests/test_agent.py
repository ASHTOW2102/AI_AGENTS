import unittest

from agent import audit


class TestInternalAPIRateLimitBypassViaHeaderAudit(unittest.TestCase):
    def test_flags_internet_facing_unverified_bypass(self):
        findings = audit([{"name": "g1", "bypass_keyed_on_client_header": True, "header_value_is_verified": False, "is_internet_facing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_verified(self):
        findings = audit([{"name": "g1", "bypass_keyed_on_client_header": True, "header_value_is_verified": True, "is_internet_facing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_unverified_bypass(self):
        findings = audit([{"name": "g1", "bypass_keyed_on_client_header": True, "header_value_is_verified": False, "is_internet_facing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
