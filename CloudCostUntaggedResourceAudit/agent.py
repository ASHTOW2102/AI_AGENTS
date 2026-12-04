"""Flags cloud resources with no cost allocation tags, making spend impossible to attribute to a team or project."""
from typing import Any


def audit(resource: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not resource.get("tags"):
        findings.append({"severity": "low", "issue": "Resource has no cost allocation tags, making spend impossible to attribute."})
    return findings
