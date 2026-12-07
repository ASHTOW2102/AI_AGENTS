"""Flags message queues storing in-flight messages with encryption at rest disabled, leaving queued message bodies readable from the underlying storage."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not queue.get("encryption_at_rest_enabled"):
        findings.append({"severity": "high", "issue": "Queue has encryption at rest disabled; queued message bodies are readable from storage."})
    return findings
