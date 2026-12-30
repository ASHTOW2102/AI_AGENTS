import unittest

from agent import audit


class TestAPIDocumentationExampleUsesRealCustomerDataAudit(unittest.TestCase):
    def test_public_doc_real_email_is_high(self):
        findings = audit([{
            "doc_page_name": "create-user-endpoint",
            "example_contains_suspected_real_data": True,
            "suspected_real_data_type": "email",
            "doc_is_publicly_published": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_clean(self):
        findings = audit([{
            "doc_page_name": "create-user-endpoint",
            "example_contains_suspected_real_data": False,
            "suspected_real_data_type": "",
            "doc_is_publicly_published": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
