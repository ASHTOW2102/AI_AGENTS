"""Audit database connection pool usage for exhaustion risk under peak load."""
from typing import Any


def audit(pools: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for pool in pools:
        name = pool.get("name", "<unknown>")
        max_connections = pool.get("max_connections", 0)
        peak_in_use = pool.get("peak_in_use", 0)
        has_queue_timeout = pool.get("has_queue_timeout", False)

        utilization = (peak_in_use / max_connections) if max_connections else 0

        if not has_queue_timeout and utilization >= 0.95:
            findings.append({
                "severity": "high",
                "issue": f"Pool '{name}' peaked at {utilization:.0%} utilization with no queue timeout configured.",
            })
        elif not has_queue_timeout and utilization >= 0.8:
            findings.append({
                "severity": "medium",
                "issue": f"Pool '{name}' peaked at {utilization:.0%} utilization, approaching exhaustion.",
            })
    return findings
