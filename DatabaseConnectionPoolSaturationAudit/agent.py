"""Flags database connection pools where active connections have exceeded the configured saturation warning threshold, risking request queuing or timeouts."""
from typing import Any


def audit(pool: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    active = pool.get("active_connections", 0)
    max_connections = pool.get("max_connections")
    warning_ratio = pool.get("saturation_warning_ratio", 0.9)
    if max_connections and active > max_connections * warning_ratio:
        findings.append({"severity": "medium", "issue": "Connection pool is approaching saturation, risking request queuing."})
    return findings
