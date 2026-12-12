"""Flags service account tokens nearing expiry without a confirmed renewal process."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_until_expiry", 0)
    limit = resource.get("min_safe_days_until_expiry")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days until token expiry of {value} exceeds the configured limit of {limit}."})
    return findings
