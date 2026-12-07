"""Flags logical/physical replication slots whose retained WAL has exceeded the configured size threshold because the consumer has fallen behind, risking disk exhaustion on the primary."""
from typing import Any


def audit(replication_slot: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    retained_wal_mb = replication_slot.get("retained_wal_mb", 0)
    threshold_mb = replication_slot.get("max_retained_wal_mb")
    if threshold_mb and retained_wal_mb > threshold_mb:
        findings.append({"severity": "high", "issue": f"Replication slot has retained {retained_wal_mb}MB of WAL, exceeding the {threshold_mb}MB threshold."})
    return findings
