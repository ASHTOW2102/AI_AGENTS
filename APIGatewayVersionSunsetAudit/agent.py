"""Flags API gateway routes approaching sunset with less notice period remaining than policy requires."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_since_sunset_notice", 0)
    limit = resource.get("min_sunset_notice_days")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days of sunset notice remaining of {value} exceeds the configured limit of {limit}."})
    return findings
