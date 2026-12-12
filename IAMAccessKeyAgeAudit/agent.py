"""Flags IAM access keys older than the organization's maximum rotation age."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("key_age_days", 0)
    limit = resource.get("max_key_age_days")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Access key age of {value} exceeds the configured limit of {limit}."})
    return findings
