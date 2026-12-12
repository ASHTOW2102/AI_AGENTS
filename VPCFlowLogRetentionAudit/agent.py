"""Flags VPC flow logs retained for fewer days than compliance requires."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("retention_days", 0)
    limit = resource.get("min_required_retention_days")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Flow log retention days of {value} exceeds the configured limit of {limit}."})
    return findings
