"""Flags queues with no maximum receive count / dead-letter redirect configured, letting a malformed poison-pill message loop forever and block the queue."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not queue.get("max_receive_count"):
        findings.append({"severity": "medium", "issue": "Queue has no max receive count/dead-letter redirect, risking a poison-pill message looping forever."})
    return findings
