import unittest

from agent import audit


class TestSunsetAPIVersionHeaderGapAudit(unittest.TestCase):
    def test_flags_imminent_sunset_without_header(self):
        findings = audit([{"name": "v1", "is_deprecated": True, "sends_deprecation_header": False, "days_until_sunset": 10}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_header(self):
        findings = audit([{"name": "v1", "is_deprecated": True, "sends_deprecation_header": True, "days_until_sunset": 10}])
        self.assertEqual(findings, [])

    def test_medium_without_sunset_date(self):
        findings = audit([{"name": "v1", "is_deprecated": True, "sends_deprecation_header": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
