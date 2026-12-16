"""Audit outbound webhook delivery for missing retry backoff."""
from typing import Any


def audit(webhooks: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for webhook in webhooks:
        name = webhook.get("name", "<unknown>")
        retries_on_failure = webhook.get("retries_on_failure", False)
        has_exponential_backoff = webhook.get("has_exponential_backoff", False)
        max_retries = webhook.get("max_retries", 0)

        if retries_on_failure and not has_exponential_backoff and max_retries >= 3:
            findings.append({
                "severity": "high",
                "issue": f"Webhook '{name}' retries up to {max_retries} times with no exponential backoff.",
            })
        elif retries_on_failure and not has_exponential_backoff:
            findings.append({
                "severity": "medium",
                "issue": f"Webhook '{name}' retries without exponential backoff.",
            })
    return findings
