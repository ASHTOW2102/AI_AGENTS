"""Flags log entries containing more unredacted PII fields than policy allows."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("unredacted_pii_field_count", 0)
    limit = resource.get("max_allowed_pii_fields")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Unredacted PII field count of {value} exceeds the configured limit of {limit}."})
    return findings
