import unittest
from agent import audit


class KubernetesEtcdBackupAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"etcd_backup_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"etcd_backup_enabled": True}))
