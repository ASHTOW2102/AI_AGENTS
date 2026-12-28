import unittest

from agent import audit


class TestMobileAppBackgroundLocationPermissionScopeCreepAudit(unittest.TestCase):
    def test_unneeded_background_collection_many_users_is_high(self):
        findings = audit([{
            "feature_name": "nearby-deals",
            "requests_background_location": True,
            "functionally_needs_background_access": False,
            "collects_location_when_app_closed": True,
            "active_user_count": 200000,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_background_needed(self):
        findings = audit([{
            "feature_name": "nearby-deals",
            "requests_background_location": True,
            "functionally_needs_background_access": True,
            "collects_location_when_app_closed": True,
            "active_user_count": 200000,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
