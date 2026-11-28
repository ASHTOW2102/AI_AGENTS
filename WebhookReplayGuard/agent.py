"""Flags signed webhooks whose signature does not include a timestamp, letting a captured request be replayed indefinitely with a still-valid signature."""
from typing import Any


def audit(webhook: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if webhook.get("signs_payload") and not webhook.get("includes_timestamp_in_signature"):
        findings.append({"severity": "high", "issue": "Webhook signature does not include a timestamp, enabling indefinite replay."})
    return findings
