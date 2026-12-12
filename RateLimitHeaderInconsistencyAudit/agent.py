"""Flags API gateways returning rate-limit headers that disagree with actual throttling more than the acceptable count."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("inconsistent_header_count", 0)
    limit = resource.get("max_acceptable_inconsistencies")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Inconsistent rate-limit header count of {value} exceeds the configured limit of {limit}."})
    return findings
