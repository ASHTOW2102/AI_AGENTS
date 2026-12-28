"""Flags idempotency key stores scoped globally instead of per-account."""

from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("endpoint_name", "unknown")
        key_scoped_per_account = endpoint.get("idempotency_key_scoped_per_account", False)
        returns_cached_response_body = endpoint.get("returns_cached_response_body", False)
        is_financial_operation = endpoint.get("is_financial_operation", False)

        if key_scoped_per_account:
            continue

        if returns_cached_response_body and is_financial_operation:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} scopes idempotency keys globally, not per-account, and returns "
                    "the full cached response body for a financial operation, risking one "
                    "user receiving another user's cached result."
                ),
            })
        elif returns_cached_response_body:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} scopes idempotency keys globally, not per-account, and returns "
                    "the full cached response body, risking cross-account data leakage."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} scopes idempotency keys globally instead of per-account."
                ),
            })
    return findings
