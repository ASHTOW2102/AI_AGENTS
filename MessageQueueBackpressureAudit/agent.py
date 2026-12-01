"""Flags queues where producer throughput exceeds consumer throughput with no backpressure mechanism, guaranteeing an ever-growing backlog."""
from typing import Any


def audit(queue: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    producer = queue.get("producer_throughput_per_sec", 0)
    consumer = queue.get("consumer_throughput_per_sec", 0)
    if producer > consumer and not queue.get("has_backpressure_mechanism"):
        findings.append({"severity": "high", "issue": f"Producer throughput ({producer}/s) exceeds consumer throughput ({consumer}/s) with no backpressure mechanism."})
    return findings
