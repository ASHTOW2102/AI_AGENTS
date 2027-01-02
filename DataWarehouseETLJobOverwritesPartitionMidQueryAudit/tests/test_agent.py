import unittest

from agent import audit


class TestDataWarehouseETLJobOverwritesPartitionMidQueryAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "overwrites_partition_in_place": True, "no_query_isolation_during_load": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "overwrites_partition_in_place": False, "no_query_isolation_during_load": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "overwrites_partition_in_place": True, "no_query_isolation_during_load": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
