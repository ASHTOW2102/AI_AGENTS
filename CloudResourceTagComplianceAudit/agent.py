"""Flags cloud resources missing one or more organization-required tags, breaking cost allocation and ownership tracking."""
from typing import Any


def audit(resource: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    required = resource.get("required_tags", [])
    present = resource.get("present_tags", [])
    missing = [t for t in required if t not in present]
    if missing:
        findings.append({"severity": "low", "issue": f"Resource is missing required tags: {missing}"})
    return findings
