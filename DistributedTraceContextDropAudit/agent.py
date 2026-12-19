"""Audit service boundaries for dropped distributed-trace context."""
from typing import Any


def audit(hops: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for hop in hops:
        name = hop.get("name", "<unknown>")
        propagates_trace_context = hop.get("propagates_trace_context", False)
        is_async_boundary = hop.get("is_async_boundary", False)

        if not propagates_trace_context and is_async_boundary:
            findings.append({
                "severity": "medium",
                "issue": f"Async boundary '{name}' drops distributed-trace context.",
            })
        elif not propagates_trace_context:
            findings.append({
                "severity": "low",
                "issue": f"Hop '{name}' drops distributed-trace context.",
            })
    return findings
