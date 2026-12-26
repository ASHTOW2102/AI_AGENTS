import unittest

from agent import audit


class TestSearchAutocompletePrivateDataLeakAudit(unittest.TestCase):
    def test_flags_private_records_unfiltered(self):
        findings = audit([{"name": "i1", "suggestions_drawn_from_all_users": True, "filters_by_requester_permissions": False, "includes_private_records": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_filtering(self):
        findings = audit([{"name": "i1", "suggestions_drawn_from_all_users": True, "filters_by_requester_permissions": True, "includes_private_records": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonprivate_unfiltered(self):
        findings = audit([{"name": "i1", "suggestions_drawn_from_all_users": True, "filters_by_requester_permissions": False, "includes_private_records": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
