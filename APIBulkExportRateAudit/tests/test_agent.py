import unittest
from agent import audit


class APIBulkExportRateAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"supports_bulk_export": True, "rate_limited": False}))

    def test_ok(self):
        self.assertFalse(audit({"supports_bulk_export": True, "rate_limited": True}))
