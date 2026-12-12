"""Flags S3 buckets that have gone without a lifecycle policy review longer than the allowed period."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_without_lifecycle_rule", 0)
    limit = resource.get("max_days_without_rule")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days without a lifecycle rule of {value} exceeds the configured limit of {limit}."})
    return findings
