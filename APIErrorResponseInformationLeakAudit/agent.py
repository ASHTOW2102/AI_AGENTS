"""Audit API error responses for stack traces or internal details leaked to external callers."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ep in endpoints:
        path = ep.get("path", "<unknown>")
        leaks_stack_trace = ep.get("leaks_stack_trace", False)
        leaks_internal_hostnames = ep.get("leaks_internal_hostnames", False)
        is_public = ep.get("is_public", False)

        if is_public and leaks_stack_trace:
            findings.append({
                "severity": "high",
                "issue": f"Public endpoint '{path}' leaks stack traces in error responses.",
            })
        elif is_public and leaks_internal_hostnames:
            findings.append({
                "severity": "medium",
                "issue": f"Public endpoint '{path}' leaks internal hostnames in error responses.",
            })
    return findings
