"""Flags customer-facing error responses that leak raw stack traces or internal exception text."""

from typing import Any


def audit(error_responses: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for response in error_responses:
        name = response.get("endpoint_name", "unknown")
        includes_stack_trace = response.get("includes_stack_trace", False)
        includes_sql_fragment = response.get("includes_sql_fragment", False)
        is_publicly_reachable = response.get("is_publicly_reachable", False)

        if not includes_stack_trace and not includes_sql_fragment:
            continue

        if includes_sql_fragment and is_publicly_reachable:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} leaks a SQL fragment in its public-facing error response, which "
                    "can help an attacker map the database schema."
                ),
            })
        elif includes_stack_trace and is_publicly_reachable:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} leaks a raw stack trace in its public-facing error response."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} includes internal exception detail in its error response, though "
                    "not publicly reachable today."
                ),
            })
    return findings
