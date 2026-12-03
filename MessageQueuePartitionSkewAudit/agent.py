"""Flags topics whose busiest partition carries far more messages than its quietest, concentrating consumer load on a single partition instead of spreading it evenly."""
from typing import Any


def audit(topic: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    counts = [c for c in topic.get("partition_message_counts", []) if c > 0]
    if counts and max(counts) > 2 * min(counts):
        findings.append({"severity": "medium", "issue": f"Partition message counts are skewed: max {max(counts)} vs min {min(counts)}."})
    return findings
