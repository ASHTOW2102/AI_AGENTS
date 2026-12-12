"""Flags OAuth clients granted more scopes than the application declares it needs."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("granted_scope_count", 0)
    limit = resource.get("max_expected_scope_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Granted OAuth scope count of {value} exceeds the configured limit of {limit}."})
    return findings
