"""Flags log groups retained for less time than the organization's own minimum required retention, leaving a gap during later incident investigation."""
from typing import Any


def audit(log_group: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    retention = log_group.get("retention_days", 0)
    min_required = log_group.get("min_required_days", 0)
    if min_required and retention < min_required:
        findings.append({"severity": "medium", "issue": f"Log retention ({retention} days) is below the minimum required ({min_required} days)."})
    return findings
