import unittest
from agent import audit


class ContainerImageSignatureVerificationAuditTests(unittest.TestCase):

    def test_unenforced(self):
        self.assertTrue(audit({"image_signature_verification_enforced": False}))

    def test_ok(self):
        self.assertFalse(audit({"image_signature_verification_enforced": True}))
