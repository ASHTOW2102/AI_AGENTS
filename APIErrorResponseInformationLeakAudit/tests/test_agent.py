import unittest

from agent import audit


class TestAPIErrorResponseInformationLeakAudit(unittest.TestCase):
    def test_flags_stack_trace_leak(self):
        findings = audit([{"path": "/p", "leaks_stack_trace": True, "is_public": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_internal_endpoint(self):
        findings = audit([{"path": "/p", "leaks_stack_trace": True, "is_public": False}])
        self.assertEqual(findings, [])

    def test_medium_for_hostname_leak(self):
        findings = audit([{"path": "/p", "leaks_internal_hostnames": True, "is_public": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
