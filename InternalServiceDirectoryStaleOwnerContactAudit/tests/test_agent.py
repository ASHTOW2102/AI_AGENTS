import unittest

from agent import audit


class TestInternalServiceDirectoryStaleOwnerContactAudit(unittest.TestCase):
    def test_production_critical_long_unverified_is_high(self):
        findings = audit([{
            "service_name": "payments-gateway",
            "owner_contact_is_stale": True,
            "is_production_critical": True,
            "days_since_contact_verified": 400,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_current(self):
        findings = audit([{
            "service_name": "payments-gateway",
            "owner_contact_is_stale": False,
            "is_production_critical": True,
            "days_since_contact_verified": 400,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
