"""Flags application processes accumulating more leaked database connection handles than acceptable."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("leaked_handle_count", 0)
    limit = resource.get("max_acceptable_leaked_handles")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Leaked connection handle count of {value} exceeds the configured limit of {limit}."})
    return findings
