import unittest

from agent import audit


class TestMobilePushCertificateExpiryAudit(unittest.TestCase):
    def test_flags_imminent_expiry(self):
        findings = audit([{"name": "c1", "days_until_expiry": 3, "platform": "ios", "active_device_count": 1000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_distant_expiry(self):
        findings = audit([{"name": "c1", "days_until_expiry": 200, "platform": "ios", "active_device_count": 1000}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_expiry_window(self):
        findings = audit([{"name": "c1", "days_until_expiry": 20, "platform": "ios", "active_device_count": 1000}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_with_no_active_devices(self):
        findings = audit([{"name": "c1", "days_until_expiry": 3, "platform": "ios", "active_device_count": 0}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
