"""Audit serverless function configuration for cold-start latency that risks breaching the caller's timeout."""
from typing import Any


def audit(functions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for fn in functions:
        name = fn.get("name", "<unknown>")
        cold_start_ms = fn.get("cold_start_ms", 0)
        caller_timeout_ms = fn.get("caller_timeout_ms", 0)
        has_provisioned_concurrency = fn.get("has_provisioned_concurrency", False)

        if not has_provisioned_concurrency and caller_timeout_ms > 0 and cold_start_ms >= caller_timeout_ms * 0.5:
            findings.append({
                "severity": "high",
                "issue": f"Function '{name}' cold start ({cold_start_ms}ms) consumes over half of the caller's {caller_timeout_ms}ms timeout with no provisioned concurrency.",
            })
        elif not has_provisioned_concurrency and caller_timeout_ms > 0 and cold_start_ms >= caller_timeout_ms * 0.25:
            findings.append({
                "severity": "medium",
                "issue": f"Function '{name}' cold start ({cold_start_ms}ms) eats a notable share of the caller's {caller_timeout_ms}ms timeout.",
            })
    return findings
