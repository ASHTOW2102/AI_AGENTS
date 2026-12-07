"""Flags webhook receivers that validate the payload signature but not a timestamp/nonce, allowing a captured valid request to be replayed indefinitely."""
from typing import Any


def audit(webhook_receiver: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if webhook_receiver.get("validates_signature") and not webhook_receiver.get("validates_timestamp_or_nonce"):
        findings.append({"severity": "high", "issue": "Webhook receiver validates signature but not timestamp/nonce, allowing replay of captured requests."})
    return findings
