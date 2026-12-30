import unittest

from agent import audit


class TestLoadTestDataResidueInProductionDatabaseAudit(unittest.TestCase):
    def test_customer_visible_residue_is_high(self):
        findings = audit([{
            "test_name": "checkout-load-test-q4",
            "ran_against_production_database": True,
            "post_test_cleanup_confirmed": False,
            "synthetic_record_count_remaining": 5000,
            "records_visible_to_customers": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_cleanup_confirmed(self):
        findings = audit([{
            "test_name": "checkout-load-test-q4",
            "ran_against_production_database": True,
            "post_test_cleanup_confirmed": True,
            "synthetic_record_count_remaining": 5000,
            "records_visible_to_customers": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
