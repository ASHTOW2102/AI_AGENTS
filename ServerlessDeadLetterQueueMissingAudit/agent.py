"""Flags serverless functions triggered asynchronously with no dead-letter queue configured, silently discarding events after exhausting retries."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("invocation_type") == "async" and not function.get("dead_letter_queue_configured"):
        findings.append({"severity": "medium", "issue": "Async function has no dead-letter queue; failed events are discarded after retries."})
    return findings
