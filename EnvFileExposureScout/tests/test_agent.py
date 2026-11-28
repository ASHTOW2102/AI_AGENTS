import unittest
from agent import audit


class EnvFileExposureScoutTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"serves_dotfiles": True, "env_file_present_in_webroot": True}))

    def test_ok(self):
        self.assertFalse(audit({"serves_dotfiles": False, "env_file_present_in_webroot": True}))
