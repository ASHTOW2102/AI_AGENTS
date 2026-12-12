"""Flags containers restarting more frequently than the threshold indicating a crash loop."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("restart_count_last_hour", 0)
    limit = resource.get("max_restarts_per_hour")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Restart count in the last hour of {value} exceeds the configured limit of {limit}."})
    return findings
