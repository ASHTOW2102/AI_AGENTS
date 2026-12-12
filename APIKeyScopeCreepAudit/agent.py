"""Flags API keys that have accumulated more granted scopes than their original baseline."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("scope_count", 0)
    limit = resource.get("baseline_scope_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"API key scope count of {value} exceeds the configured limit of {limit}."})
    return findings
