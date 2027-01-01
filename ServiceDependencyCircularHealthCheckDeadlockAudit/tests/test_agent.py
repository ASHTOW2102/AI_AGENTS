import unittest

from agent import audit


class TestServiceDependencyCircularHealthCheckDeadlockAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "health_check_depends_on_peer": True, "peer_health_check_depends_back": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "health_check_depends_on_peer": False, "peer_health_check_depends_back": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "health_check_depends_on_peer": True, "peer_health_check_depends_back": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
