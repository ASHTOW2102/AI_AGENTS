import unittest

from agent import audit


class TestContainerUnnecessaryPrivilegeAudit(unittest.TestCase):
    def test_flags_internet_facing_privileged_container(self):
        findings = audit([{"name": "c1", "is_privileged": True, "needs_host_device_access": False, "is_internet_facing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_needed(self):
        findings = audit([{"name": "c1", "is_privileged": True, "needs_host_device_access": True, "is_internet_facing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_privileged_container(self):
        findings = audit([{"name": "c1", "is_privileged": True, "needs_host_device_access": False, "is_internet_facing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
