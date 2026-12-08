"""Flags GraphQL endpoints that allow an unbounded number of field aliases in a single query, letting a caller request the same expensive field hundreds of times to exhaust resources."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("allows_field_aliasing") and not endpoint.get("alias_count_limit"):
        findings.append({"severity": "high", "issue": "GraphQL endpoint allows unbounded field aliasing, enabling resource exhaustion via alias overload."})
    return findings
