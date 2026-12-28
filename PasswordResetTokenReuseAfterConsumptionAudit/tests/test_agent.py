import unittest

from agent import audit


class TestPasswordResetTokenReuseAfterConsumptionAudit(unittest.TestCase):
    def test_detected_reuse_is_high(self):
        findings = audit([{
            "flow_name": "self-service-reset",
            "invalidates_token_on_use": False,
            "token_ttl_minutes": 15,
            "recent_reuse_attempts_detected": 3,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_invalidated(self):
        findings = audit([{
            "flow_name": "self-service-reset",
            "invalidates_token_on_use": True,
            "token_ttl_minutes": 15,
            "recent_reuse_attempts_detected": 3,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
