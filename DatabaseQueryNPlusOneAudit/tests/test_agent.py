import unittest

from agent import audit


class TestDatabaseQueryNPlusOneAudit(unittest.TestCase):
    def test_flags_classic_n_plus_one(self):
        findings = audit([{"endpoint": "/list", "query_count": 50, "result_row_count": 50, "uses_eager_loading": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_eager_loading(self):
        findings = audit([{"endpoint": "/list", "query_count": 50, "result_row_count": 50, "uses_eager_loading": True}])
        self.assertEqual(findings, [])

    def test_medium_for_approaching_pattern(self):
        findings = audit([{"endpoint": "/list", "query_count": 30, "result_row_count": 50, "uses_eager_loading": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_flat_query_count(self):
        findings = audit([{"endpoint": "/list", "query_count": 2, "result_row_count": 50, "uses_eager_loading": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
