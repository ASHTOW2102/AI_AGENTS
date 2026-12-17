"""Audit idempotency-key retention windows against client retry behavior."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        idempotency_window_minutes = endpoint.get("idempotency_window_minutes")
        typical_retry_window_minutes = endpoint.get("typical_retry_window_minutes", 0)

        if idempotency_window_minutes is None:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{name}' has no idempotency-key retention window at all.",
            })
        elif idempotency_window_minutes < typical_retry_window_minutes:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' retains idempotency keys for {idempotency_window_minutes}m, shorter than its {typical_retry_window_minutes}m retry window.",
            })
    return findings
