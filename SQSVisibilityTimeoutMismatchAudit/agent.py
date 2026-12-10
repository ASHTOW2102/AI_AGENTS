"""Flags SQS queues whose visibility timeout is shorter than the consumer's expected processing time, causing duplicate delivery."""
from typing import Any


def audit(queue: dict) -> list[dict[str, str]]:
    findings = []
    visibility = queue.get("visibility_timeout_seconds", 30)
    processing = queue.get("expected_processing_seconds", 0)
    if processing > visibility:
        findings.append({"severity": "high", "issue": f"Expected processing time {processing}s exceeds visibility timeout {visibility}s, risking duplicate delivery."})
    return findings
