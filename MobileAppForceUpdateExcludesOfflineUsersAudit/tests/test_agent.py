import unittest

from agent import audit


class TestMobileAppForceUpdateExcludesOfflineUsersAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "force_update_check_requires_network": True, "blocks_app_launch_until_checked": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "force_update_check_requires_network": False, "blocks_app_launch_until_checked": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "force_update_check_requires_network": True, "blocks_app_launch_until_checked": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
