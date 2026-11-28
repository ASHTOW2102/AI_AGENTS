import unittest
from agent import audit


class StaticAssetCacheLeakWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_personalized": True, "cacheable": True, "vary_header_includes_auth": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_personalized": True, "cacheable": True, "vary_header_includes_auth": True}))
