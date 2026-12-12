"""Flags application configs pinned to a secrets manager version too far behind the latest rotation."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("versions_behind_latest", 0)
    limit = resource.get("max_versions_behind")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Secret versions behind latest of {value} exceeds the configured limit of {limit}."})
    return findings
