"""Flags databases that require high availability but have zero configured replicas, meaning the primary is a single point of failure."""
from typing import Any


def audit(replication: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if replication.get("requires_high_availability") and replication.get("replica_count", 0) == 0:
        findings.append({"severity": "high", "issue": "High-availability database has zero configured replicas."})
    return findings
