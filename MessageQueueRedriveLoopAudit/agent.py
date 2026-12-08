"""Flags dead-letter queue redrive configurations where the DLQ's redrive policy points back at the original source queue, creating an infinite redrive loop."""
from typing import Any


def audit(redrive_policy: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if redrive_policy.get("dlq_redrive_target") == redrive_policy.get("original_source_queue"):
        findings.append({"severity": "high", "issue": "DLQ redrive policy points back at the original source queue, creating an infinite loop."})
    return findings
