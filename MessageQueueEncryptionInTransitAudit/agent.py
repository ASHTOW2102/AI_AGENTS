"""Flags message queues with no encryption in transit, exposing message contents to anyone able to observe the network path."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not queue.get("encryption_in_transit_enabled"):
        findings.append({"severity": "high", "issue": "Queue has no encryption in transit enabled."})
    return findings
