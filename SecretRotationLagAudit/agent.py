"""Flags secrets that have gone unrotated longer than the configured maximum interval."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_since_last_rotation", 0)
    limit = resource.get("max_rotation_interval_days")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days since last secret rotation of {value} exceeds the configured limit of {limit}."})
    return findings
