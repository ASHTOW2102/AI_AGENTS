"""Flags distributed locks held longer than the safe maximum, risking contention or deadlock-like stalls."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("hold_time_ms", 0)
    limit = resource.get("max_safe_hold_time_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Lock hold time of {value} exceeds the configured limit of {limit}."})
    return findings
