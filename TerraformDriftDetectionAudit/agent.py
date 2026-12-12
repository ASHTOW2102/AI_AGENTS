"""Flags Terraform-managed infrastructure with more drifted resources than the acceptable threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("drifted_resource_count", 0)
    limit = resource.get("max_acceptable_drifted_resources")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Drifted resource count of {value} exceeds the configured limit of {limit}."})
    return findings
