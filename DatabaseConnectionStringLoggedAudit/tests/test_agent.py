import unittest

from agent import audit


class TestDatabaseConnectionStringLoggedAudit(unittest.TestCase):
    def test_flags_credentials_in_log(self):
        findings = audit([{"location": "f.py:10", "logs_connection_string": True, "connection_string_has_credentials": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_logged(self):
        findings = audit([{"location": "f.py:10", "logs_connection_string": False}])
        self.assertEqual(findings, [])

    def test_medium_without_credentials(self):
        findings = audit([{"location": "f.py:10", "logs_connection_string": True, "connection_string_has_credentials": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
