"""Flags GraphQL servers without query depth limits, which are vulnerable to deeply nested query denial-of-service."""
from typing import Any


def audit(server_config: dict) -> list[dict[str, str]]:
    findings = []
    if not server_config.get("max_query_depth"):
        findings.append({"severity": "high", "issue": "No maximum query depth configured, allowing deeply nested queries."})
    max_complexity = server_config.get("max_query_complexity")
    if max_complexity and server_config.get("observed_max_complexity", 0) > max_complexity:
        findings.append({"severity": "medium", "issue": "Observed query complexity has exceeded the configured maximum."})
    return findings
