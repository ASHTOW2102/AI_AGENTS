import unittest

from agent import audit


class TestServiceConfigDriftAcrossEnvironmentsAudit(unittest.TestCase):
    def test_behavior_affecting_drift_is_high(self):
        findings = audit([{
            "service_name": "checkout",
            "config_key": "new_pricing_engine_enabled",
            "staging_value": True,
            "production_value": False,
            "is_intentional_override": False,
            "affects_feature_behavior": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_intentional(self):
        findings = audit([{
            "service_name": "checkout",
            "config_key": "new_pricing_engine_enabled",
            "staging_value": True,
            "production_value": False,
            "is_intentional_override": True,
            "affects_feature_behavior": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
