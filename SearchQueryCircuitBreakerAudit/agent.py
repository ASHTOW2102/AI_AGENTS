"""Flags search service clients with no circuit breaker configured, letting a degraded search backend cascade failures into the calling service."""
from typing import Any


def audit(search_client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not search_client.get("circuit_breaker_enabled"):
        findings.append({"severity": "medium", "issue": "Search client has no circuit breaker; a degraded backend can cascade failures."})
    return findings
