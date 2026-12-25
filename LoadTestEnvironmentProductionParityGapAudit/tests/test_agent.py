import unittest

from agent import audit


class TestLoadTestEnvironmentProductionParityGapAudit(unittest.TestCase):
    def test_flags_undersized_with_data_mismatch(self):
        findings = audit([{"name": "t1", "env_instance_count": 2, "prod_instance_count": 20, "env_matches_prod_data_volume": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sized_appropriately(self):
        findings = audit([{"name": "t1", "env_instance_count": 18, "prod_instance_count": 20, "env_matches_prod_data_volume": False}])
        self.assertEqual(findings, [])

    def test_medium_for_undersized_with_matching_data(self):
        findings = audit([{"name": "t1", "env_instance_count": 2, "prod_instance_count": 20, "env_matches_prod_data_volume": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
