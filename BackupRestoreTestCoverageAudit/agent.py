"""Flags backup systems that have gone too long since the last successful restore test."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_since_last_restore_test", 0)
    limit = resource.get("max_days_since_restore_test")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days since last restore test of {value} exceeds the configured limit of {limit}."})
    return findings
