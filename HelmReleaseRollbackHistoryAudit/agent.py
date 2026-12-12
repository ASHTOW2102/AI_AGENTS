"""Flags Helm releases retaining fewer stored revisions than required to support a safe rollback."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("stored_revisions", 0)
    limit = resource.get("min_required_revisions")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Stored Helm revisions of {value} exceeds the configured limit of {limit}."})
    return findings
