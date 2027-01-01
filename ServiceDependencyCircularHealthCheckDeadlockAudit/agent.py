"""Audit service health checks for circular dependency deadlocks."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("health_check_depends_on_peer", False)
        flag_b = item.get("peer_health_check_depends_back", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Health check for '{name}' depends on a peer whose health check depends back on it.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Health check for '{name}' depends on a peer service.",
            })
    return findings
