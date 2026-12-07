import unittest
from agent import audit


class DNSMXRecordSPFAlignmentAuditTests(unittest.TestCase):

    def test_misaligned(self):
        self.assertTrue(audit({"mx_host": "mail.example.com", "spf_includes": ["sendgrid.net"]}))

    def test_ok(self):
        self.assertFalse(audit({"mx_host": "mail.example.com", "spf_includes": ["mail.example.com"]}))
