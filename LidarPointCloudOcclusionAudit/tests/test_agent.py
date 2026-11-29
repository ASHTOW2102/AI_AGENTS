import unittest
from agent import audit


class LidarPointCloudOcclusionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"occluded_fov_percentage": 30, "max_acceptable_occlusion_percentage": 10}))

    def test_ok(self):
        self.assertFalse(audit({"occluded_fov_percentage": 5, "max_acceptable_occlusion_percentage": 10}))
