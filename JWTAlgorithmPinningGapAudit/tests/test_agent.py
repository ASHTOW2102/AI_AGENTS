import unittest

from agent import audit


class TestJWTAlgorithmPinningGapAudit(unittest.TestCase):
    def test_flags_none_algorithm(self):
        findings = audit([{"name": "v1", "pins_expected_algorithm": True, "accepts_none_algorithm": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_pinned(self):
        findings = audit([{"name": "v1", "pins_expected_algorithm": True, "accepts_none_algorithm": False}])
        self.assertEqual(findings, [])

    def test_flags_unpinned_algorithm(self):
        findings = audit([{"name": "v1", "pins_expected_algorithm": False, "accepts_none_algorithm": False}])
        self.assertEqual(findings[0]["severity"], "high")


if __name__ == "__main__":
    unittest.main()
