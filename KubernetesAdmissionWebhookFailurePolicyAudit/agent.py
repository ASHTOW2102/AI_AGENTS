"""Flags validating/mutating admission webhooks configured with failurePolicy: Ignore, meaning requests proceed unchecked when the webhook is unreachable."""
from typing import Any


def audit(webhook: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if webhook.get("failure_policy") == "Ignore":
        findings.append({"severity": "medium", "issue": "Admission webhook uses failurePolicy: Ignore, letting requests proceed unchecked if unreachable."})
    return findings
