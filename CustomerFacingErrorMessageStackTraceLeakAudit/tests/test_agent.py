import unittest

from agent import audit


class TestCustomerFacingErrorMessageStackTraceLeakAudit(unittest.TestCase):
    def test_public_sql_fragment_is_high(self):
        findings = audit([{
            "endpoint_name": "search-api",
            "includes_stack_trace": False,
            "includes_sql_fragment": True,
            "is_publicly_reachable": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_clean(self):
        findings = audit([{
            "endpoint_name": "search-api",
            "includes_stack_trace": False,
            "includes_sql_fragment": False,
            "is_publicly_reachable": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
