"""Flags DNS records configured with a TTL longer than recommended for records expected to change."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("ttl_seconds", 0)
    limit = resource.get("max_recommended_ttl_seconds")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"DNS record TTL of {value} exceeds the configured limit of {limit}."})
    return findings
