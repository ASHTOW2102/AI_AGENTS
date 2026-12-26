import unittest

from agent import audit


class TestDockerImageLayerSecretBakedInAudit(unittest.TestCase):
    def test_flags_public_image_with_secret(self):
        findings = audit([{"name": "i1", "secret_in_intermediate_layer": True, "removed_in_later_layer": True, "is_publicly_pushed": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_without_secret(self):
        findings = audit([{"name": "i1", "secret_in_intermediate_layer": False, "removed_in_later_layer": True, "is_publicly_pushed": True}])
        self.assertEqual(findings, [])

    def test_medium_for_private_image_with_secret(self):
        findings = audit([{"name": "i1", "secret_in_intermediate_layer": True, "removed_in_later_layer": True, "is_publicly_pushed": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
