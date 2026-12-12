"""Flags deprecated API endpoints missing the deprecation header on more routes than allowed."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("deprecated_endpoints_without_header", 0)
    limit = resource.get("max_allowed_without_header")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Deprecated endpoints missing header of {value} exceeds the configured limit of {limit}."})
    return findings
