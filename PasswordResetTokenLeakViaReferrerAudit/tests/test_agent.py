import unittest

from agent import audit


class TestPasswordResetTokenLeakViaReferrerAudit(unittest.TestCase):
    def test_flags_third_party_leak_risk(self):
        findings = audit([{"name": "p1", "token_in_query_string": True, "loads_third_party_resources": True, "sets_referrer_policy": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_referrer_policy(self):
        findings = audit([{"name": "p1", "token_in_query_string": True, "loads_third_party_resources": True, "sets_referrer_policy": True}])
        self.assertEqual(findings, [])

    def test_medium_without_third_party_resources(self):
        findings = audit([{"name": "p1", "token_in_query_string": True, "loads_third_party_resources": False, "sets_referrer_policy": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
