"""Flags load shedding systems dropping a higher percentage of requests than the acceptable threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("shed_request_pct", 0)
    limit = resource.get("max_acceptable_shed_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Shed request percentage of {value} exceeds the configured limit of {limit}."})
    return findings
