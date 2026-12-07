import unittest
from agent import audit


class ContainerAddedCapabilityAuditTests(unittest.TestCase):

    def test_undocumented(self):
        self.assertTrue(audit({"added_capabilities": ["SYS_ADMIN"], "justification_documented": False}))

    def test_ok(self):
        self.assertFalse(audit({"added_capabilities": ["SYS_ADMIN"], "justification_documented": True}))
