"""Flags repositories where pre-commit or pre-push hooks were bypassed more than the acceptable count in a week."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("bypass_count_last_week", 0)
    limit = resource.get("max_acceptable_bypasses")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Hook bypass count of {value} exceeds the configured limit of {limit}."})
    return findings
