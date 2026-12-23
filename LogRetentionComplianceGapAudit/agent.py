"""Audit log stream retention settings against required compliance minimums."""
from typing import Any


def audit(streams: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for stream in streams:
        name = stream.get("name", "<unknown>")
        retention_days = stream.get("retention_days", 0)
        required_days = stream.get("required_days", 0)
        is_audit_log = stream.get("is_audit_log", False)

        if is_audit_log and retention_days < required_days:
            findings.append({
                "severity": "high",
                "issue": f"Audit log stream '{name}' retains {retention_days}d but policy requires {required_days}d.",
            })
        elif not is_audit_log and retention_days < required_days:
            findings.append({
                "severity": "medium",
                "issue": f"Log stream '{name}' retains {retention_days}d but policy requires {required_days}d.",
            })
    return findings
