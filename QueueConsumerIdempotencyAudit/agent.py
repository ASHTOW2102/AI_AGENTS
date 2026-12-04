"""Flags queue consumers with no idempotency key check, causing duplicate message redelivery to be processed more than once."""
from typing import Any


def audit(consumer: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not consumer.get("idempotency_check_enabled"):
        findings.append({"severity": "medium", "issue": "Consumer has no idempotency check; redelivered messages may be processed twice."})
    return findings
