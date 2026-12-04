"""Flags queues whose visibility timeout is shorter than the worker's typical processing time, causing duplicate delivery of in-flight messages."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    visibility_timeout = queue.get("visibility_timeout_seconds", 0)
    processing_time = queue.get("typical_processing_seconds")
    if processing_time and visibility_timeout < processing_time:
        findings.append({"severity": "medium", "issue": "Visibility timeout is shorter than typical processing time, causing duplicate delivery."})
    return findings
