"""Flags RabbitMQ queues without mirroring/quorum replication in a clustered deployment, risking message loss on node failure."""
from typing import Any


def audit(queue: dict) -> list[dict[str, str]]:
    findings = []
    if queue.get("cluster_size", 1) > 1 and queue.get("queue_type") == "classic" and not queue.get("mirrored"):
        findings.append({"severity": "high", "issue": "Classic queue in a clustered deployment is not mirrored, risking loss on node failure."})
    return findings
