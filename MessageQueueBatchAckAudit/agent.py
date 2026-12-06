"""Flags queue consumers that acknowledge an entire batch as one unit, losing individually failed messages in the batch to silent drop instead of redelivery."""
from typing import Any


def audit(consumer: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if consumer.get("processes_in_batches") and not consumer.get("per_message_ack_enabled"):
        findings.append({"severity": "medium", "issue": "Consumer acks entire batches as one unit; individually failed messages are silently dropped."})
    return findings
