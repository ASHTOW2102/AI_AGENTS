"""Flags table partitions whose row count has diverged from the average partition size by more than the configured skew ratio, indicating an uneven partition key distribution."""
from typing import Any


def audit(partition: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    row_count = partition.get("row_count", 0)
    average_row_count = partition.get("average_partition_row_count")
    max_skew_ratio = partition.get("max_skew_ratio", 2.0)
    if average_row_count and row_count > average_row_count * max_skew_ratio:
        findings.append({"severity": "medium", "issue": "Partition row count is heavily skewed above the average, indicating an uneven partition key."})
    return findings
