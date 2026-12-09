"""Flags message queues without a configured dead-letter queue, risking silent message loss on repeated failures."""
from typing import Any


def audit(queue: dict) -> list[dict[str, str]]:
    findings = []
    if not queue.get("dead_letter_queue_configured"):
        findings.append({"severity": "high", "issue": "No dead-letter queue configured; repeatedly failing messages will be lost."})
    max_receives = queue.get("max_receive_count")
    if max_receives and max_receives < 1:
        findings.append({"severity": "medium", "issue": "Max receive count is less than 1, which prevents any retry."})
    return findings
