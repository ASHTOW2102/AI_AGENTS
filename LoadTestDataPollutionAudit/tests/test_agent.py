import unittest

from agent import audit


class TestLoadTestDataPollutionAudit(unittest.TestCase):
    def test_flags_large_unmarked_write(self):
        findings = audit([{"name": "t1", "writes_to_production": True, "marks_records_as_synthetic": False, "records_written": 50000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_marked(self):
        findings = audit([{"name": "t1", "writes_to_production": True, "marks_records_as_synthetic": True, "records_written": 50000}])
        self.assertEqual(findings, [])

    def test_medium_for_small_unmarked_write(self):
        findings = audit([{"name": "t1", "writes_to_production": True, "marks_records_as_synthetic": False, "records_written": 50}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
