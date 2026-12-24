"""Audit gRPC call chains for missing deadline propagation across service hops."""
from typing import Any


def audit(calls: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for call in calls:
        name = call.get("name", "<unknown>")
        propagates_deadline = call.get("propagates_deadline", False)
        hop_count = call.get("hop_count", 1)
        is_critical_path = call.get("is_critical_path", False)

        if not propagates_deadline and is_critical_path and hop_count >= 3:
            findings.append({
                "severity": "high",
                "issue": f"Call chain '{name}' spans {hop_count} hops on a critical path without propagating the deadline, risking cascading timeouts.",
            })
        elif not propagates_deadline and hop_count >= 3:
            findings.append({
                "severity": "medium",
                "issue": f"Call chain '{name}' spans {hop_count} hops without propagating the deadline.",
            })
    return findings
