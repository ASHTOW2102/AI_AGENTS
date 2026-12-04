"""Flags queues requiring strict message ordering that are configured with standard (non-FIFO) delivery, risking out-of-order processing."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if queue.get("requires_strict_ordering") and not queue.get("is_fifo"):
        findings.append({"severity": "high", "issue": "Queue requires strict ordering but is configured as standard (non-FIFO), risking out-of-order processing."})
    return findings
