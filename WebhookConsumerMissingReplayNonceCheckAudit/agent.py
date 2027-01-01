"""Audit webhook consumers for missing replay nonce checks."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("no_nonce_replay_check", False)
        flag_b = item.get("payload_triggers_financial_action", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Webhook consumer '{name}' has no replay nonce check and triggers a financial action.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Webhook consumer '{name}' has no replay nonce check.",
            })
    return findings
