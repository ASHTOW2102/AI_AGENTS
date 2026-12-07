import unittest
from agent import audit


class KubernetesClusterRoleBindingWildcardAuditTests(unittest.TestCase):

    def test_overbroad(self):
        self.assertTrue(audit({"role_has_wildcard_permissions": True, "subject_is_broad": True}))

    def test_ok(self):
        self.assertFalse(audit({"role_has_wildcard_permissions": True, "subject_is_broad": False}))
