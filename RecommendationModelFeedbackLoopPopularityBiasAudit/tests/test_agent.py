import unittest

from agent import audit


class TestRecommendationModelFeedbackLoopPopularityBiasAudit(unittest.TestCase):
    def test_frequent_retrain_high_concentration_is_high(self):
        findings = audit([{
            "model_name": "homepage-recs",
            "trains_on_own_click_logs": True,
            "applies_exposure_bias_correction": False,
            "top_decile_item_share_of_impressions": 0.75,
            "retrain_frequency_days": 3,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_corrected(self):
        findings = audit([{
            "model_name": "homepage-recs",
            "trains_on_own_click_logs": True,
            "applies_exposure_bias_correction": True,
            "top_decile_item_share_of_impressions": 0.75,
            "retrain_frequency_days": 3,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
