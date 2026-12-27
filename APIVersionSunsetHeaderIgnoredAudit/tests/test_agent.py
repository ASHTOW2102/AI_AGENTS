import unittest

from agent import audit


class TestAPIVersionSunsetHeaderIgnoredAudit(unittest.TestCase):
    def test_past_sunset_is_high(self):
        findings = audit([{
            "client_name": "billing-sync",
            "api_version": "v1",
            "is_deprecated": True,
            "days_until_sunset": -3,
            "daily_request_volume": 5000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_deprecated(self):
        findings = audit([{
            "client_name": "reporting",
            "api_version": "v2",
            "is_deprecated": False,
            "days_until_sunset": -3,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
