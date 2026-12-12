import unittest
from agent import audit


class APIDeprecationHeaderMissingAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"deprecated_endpoints_without_header": 100, "max_allowed_without_header": 10}))

    def test_ok(self):
        self.assertFalse(audit({"deprecated_endpoints_without_header": 5, "max_allowed_without_header": 10}))
