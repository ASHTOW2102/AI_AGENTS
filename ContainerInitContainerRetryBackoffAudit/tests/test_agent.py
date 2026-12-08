import unittest
from agent import audit


class ContainerInitContainerRetryBackoffAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"has_init_containers": True, "init_container_backoff_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_init_containers": True, "init_container_backoff_configured": True}))
