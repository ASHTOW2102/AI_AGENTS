"""Flags GraphQL endpoints missing a query complexity or depth limit."""

from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("endpoint_name", "unknown")
        has_complexity_limit = endpoint.get("has_complexity_limit", False)
        has_depth_limit = endpoint.get("has_depth_limit", False)
        is_publicly_accessible = endpoint.get("is_publicly_accessible", False)
        max_observed_depth = endpoint.get("max_observed_query_depth", 0)

        if has_complexity_limit and has_depth_limit:
            continue

        if not has_complexity_limit and not has_depth_limit and is_publicly_accessible:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} is publicly accessible with no query complexity or depth limit, "
                    "allowing a single crafted query to exhaust server resources."
                ),
            })
        elif not has_depth_limit and is_publicly_accessible and max_observed_depth >= 8:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has no depth limit and has already observed queries nesting "
                    f"{max_observed_depth} levels deep."
                ),
            })
        elif not has_complexity_limit or not has_depth_limit:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} is missing a query complexity or depth limit, though it is not "
                    "publicly accessible today."
                ),
            })
    return findings
