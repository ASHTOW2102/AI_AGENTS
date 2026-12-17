"""Audit job queues for priority-driven starvation."""
from typing import Any


def audit(queues: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for queue in queues:
        name = queue.get("name", "<unknown>")
        oldest_unprocessed_minutes = queue.get("oldest_unprocessed_minutes", 0)
        has_reserved_capacity = queue.get("has_reserved_capacity", False)

        if oldest_unprocessed_minutes >= 120 and not has_reserved_capacity:
            findings.append({
                "severity": "high",
                "issue": f"Queue '{name}' has an item unprocessed for {oldest_unprocessed_minutes} minutes with no reserved worker capacity.",
            })
        elif oldest_unprocessed_minutes >= 30 and not has_reserved_capacity:
            findings.append({
                "severity": "medium",
                "issue": f"Queue '{name}' has an item unprocessed for {oldest_unprocessed_minutes} minutes.",
            })
    return findings
