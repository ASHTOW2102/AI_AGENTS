"""Flags message queue consumer groups with more starved (idle while backlog exists) consumers than acceptable."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("idle_consumer_count", 0)
    limit = resource.get("max_acceptable_idle_consumers")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Idle consumer count of {value} exceeds the configured limit of {limit}."})
    return findings
