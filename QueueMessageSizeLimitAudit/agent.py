"""Flags message queues with no enforced maximum message size, letting an oversized payload exhaust consumer memory or exceed broker limits unpredictably."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not queue.get("enforces_max_message_size"):
        findings.append({"severity": "medium", "issue": "Queue enforces no maximum message size."})
    return findings
