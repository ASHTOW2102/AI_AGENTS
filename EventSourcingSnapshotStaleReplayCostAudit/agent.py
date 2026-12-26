"""Audit event-sourced aggregates for ones whose snapshot is so stale that rebuilding state requires replaying an excessive number of events."""
from typing import Any


def audit(aggregates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for agg in aggregates:
        name = agg.get("name", "<unknown>")
        events_since_last_snapshot = agg.get("events_since_last_snapshot", 0)
        snapshot_interval_target = agg.get("snapshot_interval_target", 1000)
        is_hot_path = agg.get("is_hot_path", False)

        if is_hot_path and events_since_last_snapshot >= snapshot_interval_target * 5:
            findings.append({
                "severity": "high",
                "issue": f"Hot-path aggregate '{name}' has {events_since_last_snapshot} events since its last snapshot (target: {snapshot_interval_target}), making replay slow on every load.",
            })
        elif events_since_last_snapshot >= snapshot_interval_target * 5:
            findings.append({
                "severity": "medium",
                "issue": f"Aggregate '{name}' has {events_since_last_snapshot} events since its last snapshot (target: {snapshot_interval_target}).",
            })
    return findings
