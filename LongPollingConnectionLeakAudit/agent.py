"""Audit long-polling endpoints for missing server-side timeouts."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        has_server_timeout = endpoint.get("has_server_timeout", False)
        avg_open_connections = endpoint.get("avg_open_connections", 0)

        if not has_server_timeout and avg_open_connections >= 1000:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{name}' averages {avg_open_connections} open long-poll connections with no server timeout.",
            })
        elif not has_server_timeout:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' has no server-side timeout on long-poll connections.",
            })
    return findings
