import unittest

from agent import audit


class TestHardcodedIPAddressAudit(unittest.TestCase):
    def test_flags_production_hardcoded_ip(self):
        findings = audit([{"path": "f.py", "content": "HOST = '203.0.113.5'", "is_production_code": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_local_ip(self):
        findings = audit([{"path": "f.py", "content": "HOST = '127.0.0.1'", "is_production_code": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_production_code(self):
        findings = audit([{"path": "f.py", "content": "HOST = '203.0.113.5'", "is_production_code": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
