"""Flags queues whose current backlog exceeds the application's own configured maximum acceptable backlog size."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    backlog = queue.get("messages_in_queue", 0)
    max_acceptable = queue.get("max_acceptable_backlog", 0)
    if max_acceptable and backlog > max_acceptable:
        findings.append({"severity": "high", "issue": f"Queue backlog ({backlog}) exceeds the max acceptable backlog ({max_acceptable})."})
    return findings
