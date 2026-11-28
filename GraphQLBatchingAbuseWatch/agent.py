"""Flags GraphQL servers with no limit on query aliases, letting a single request batch thousands of expensive operations and bypass per-request rate limiting."""
from typing import Any


def audit(graphql_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not graphql_server.get("limits_query_aliases"):
        findings.append({"severity": "high", "issue": "No limit on query aliases; a single request can batch unlimited operations."})
    return findings
