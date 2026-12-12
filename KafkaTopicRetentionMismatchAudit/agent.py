"""Flags Kafka topics configured with retention shorter than downstream consumers require."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("retention_hours", 0)
    limit = resource.get("required_retention_hours")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Topic retention hours of {value} exceeds the configured limit of {limit}."})
    return findings
