"""Flags queues holding data subject to regional residency requirements that have cross-region replication enabled, risking data leaving its approved jurisdiction."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if queue.get("subject_to_data_residency") and queue.get("cross_region_replication_enabled"):
        findings.append({"severity": "high", "issue": "Queue has cross-region replication enabled despite being subject to data residency requirements."})
    return findings
