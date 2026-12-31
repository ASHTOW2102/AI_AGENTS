import unittest

from agent import audit


class TestContainerBaseImageUnpinnedTagFloatingAudit(unittest.TestCase):
    def test_latest_tag_production_is_high(self):
        findings = audit([{
            "image_name": "api-service",
            "base_image_tag": "latest",
            "pinned_to_digest": False,
            "deploys_to_production": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_pinned(self):
        findings = audit([{
            "image_name": "api-service",
            "base_image_tag": "latest",
            "pinned_to_digest": True,
            "deploys_to_production": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
