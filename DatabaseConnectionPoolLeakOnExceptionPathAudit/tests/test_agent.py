import unittest

from agent import audit


class TestDatabaseConnectionPoolLeakOnExceptionPathAudit(unittest.TestCase):
    def test_fast_exhaustion_is_high(self):
        findings = audit([{
            "function_name": "process_order_payment",
            "releases_connection_on_exception": False,
            "connection_pool_size": 20,
            "call_frequency_per_minute": 100,
            "recent_error_rate_percent": 5.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_released(self):
        findings = audit([{
            "function_name": "process_order_payment",
            "releases_connection_on_exception": True,
            "connection_pool_size": 20,
            "call_frequency_per_minute": 100,
            "recent_error_rate_percent": 5.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
