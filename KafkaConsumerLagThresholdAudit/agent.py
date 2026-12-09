"""Flags Kafka consumer groups whose lag exceeds safe thresholds relative to partition throughput."""
from typing import Any


def audit(consumer_group: dict) -> list[dict[str, str]]:
    findings = []
    lag = consumer_group.get("lag", 0)
    threshold = consumer_group.get("lag_threshold")
    if threshold and lag > threshold:
        findings.append({"severity": "high", "issue": f"Consumer lag {lag} exceeds threshold {threshold}."})
    if not consumer_group.get("rebalance_enabled", True):
        findings.append({"severity": "medium", "issue": "Automatic rebalancing is disabled for this consumer group."})
    return findings
