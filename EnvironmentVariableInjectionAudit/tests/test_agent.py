import unittest

from agent import audit


class TestEnvironmentVariableInjectionAudit(unittest.TestCase):
    def test_flags_shell_spawn_with_unsanitized_env(self):
        findings = audit([{"name": "c1", "env_from_user_input": True, "sanitizes_env_values": False, "spawns_shell": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sanitized(self):
        findings = audit([{"name": "c1", "env_from_user_input": True, "sanitizes_env_values": True, "spawns_shell": True}])
        self.assertEqual(findings, [])

    def test_medium_without_shell(self):
        findings = audit([{"name": "c1", "env_from_user_input": True, "sanitizes_env_values": False, "spawns_shell": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
