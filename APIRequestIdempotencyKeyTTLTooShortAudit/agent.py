"""Audit idempotency keys whose TTL expires before the client retry window closes."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("ttl_shorter_than_retry_window", False)
        flag_b = item.get("mutates_nonidempotent_resource", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Idempotency key for request '{name}' expires before the client retry window closes and guards a non-idempotent mutation.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Idempotency key for request '{name}' expires before the client retry window closes.",
            })
    return findings
