"""Flags scheduled jobs whose configured timezone offset drifts from the expected execution timezone."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("timezone_offset_drift_hours", 0)
    limit = resource.get("max_allowed_drift_hours")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Timezone offset drift of {value} exceeds the configured limit of {limit}."})
    return findings
