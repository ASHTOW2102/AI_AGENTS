"""Audit GraphQL endpoints for missing query-depth limits."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        has_depth_limit = endpoint.get("has_depth_limit", False)
        has_complexity_limit = endpoint.get("has_complexity_limit", False)
        is_public = endpoint.get("is_public", False)

        if is_public and not has_depth_limit and not has_complexity_limit:
            findings.append({
                "severity": "high",
                "issue": f"Public GraphQL endpoint '{name}' has no query depth or complexity limit.",
            })
        elif not has_depth_limit and not has_complexity_limit:
            findings.append({
                "severity": "medium",
                "issue": f"GraphQL endpoint '{name}' has no query depth or complexity limit.",
            })
    return findings
