"""Flags webhook receivers that do not verify sender signatures before processing payloads."""
from typing import Any


def audit(receiver: dict) -> list[dict[str, str]]:
    findings = []
    if not receiver.get("verifies_signature"):
        findings.append({"severity": "critical", "issue": "Webhook receiver processes payloads without verifying the sender signature."})
    if receiver.get("verifies_signature") and not receiver.get("constant_time_compare"):
        findings.append({"severity": "medium", "issue": "Signature comparison does not use constant-time comparison, risking timing attacks."})
    return findings
