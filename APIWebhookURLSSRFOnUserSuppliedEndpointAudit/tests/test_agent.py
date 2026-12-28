import unittest

from agent import audit


class TestAPIWebhookURLSSRFOnUserSuppliedEndpointAudit(unittest.TestCase):
    def test_redirects_internal_network_is_high(self):
        findings = audit([{
            "config_endpoint_name": "integrations/webhooks",
            "validates_against_internal_ip_ranges": False,
            "follows_redirects_on_delivery": True,
            "delivery_worker_runs_in_internal_network": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_validated(self):
        findings = audit([{
            "config_endpoint_name": "integrations/webhooks",
            "validates_against_internal_ip_ranges": True,
            "follows_redirects_on_delivery": True,
            "delivery_worker_runs_in_internal_network": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
