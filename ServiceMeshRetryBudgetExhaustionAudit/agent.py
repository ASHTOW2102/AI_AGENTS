"""Flags service mesh retry policies with no retry budget cap on top of per-request retries."""

from typing import Any


def audit(retry_policies: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for policy in retry_policies:
        name = policy.get("service_name", "unknown")
        max_retries_per_request = policy.get("max_retries_per_request", 0)
        has_retry_budget = policy.get("has_retry_budget_cap", False)
        downstream_dependency_count = policy.get("downstream_dependency_count", 0)
        is_in_critical_call_chain = policy.get("is_in_critical_call_chain", False)

        if has_retry_budget or max_retries_per_request == 0:
            continue

        amplification_factor = (max_retries_per_request + 1) ** max(downstream_dependency_count, 1)

        if amplification_factor >= 8 and is_in_critical_call_chain:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} retries up to {max_retries_per_request} times per request across "
                    f"{downstream_dependency_count} downstream calls with no retry budget cap, "
                    f"a potential {amplification_factor}x amplification in a critical call chain."
                ),
            })
        elif amplification_factor >= 8:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has no retry budget cap and a potential {amplification_factor}x "
                    "request amplification under a downstream slowdown."
                ),
            })
        elif max_retries_per_request >= 3:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} allows {max_retries_per_request} retries per request with no "
                    "overall retry budget cap."
                ),
            })
    return findings
