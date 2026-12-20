"""Audit push-notification tokens for long-stale invalid entries."""
from typing import Any


def audit(tokens: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for token in tokens:
        token_id = token.get("token_id", "<unknown>")
        days_since_last_failure = token.get("days_since_last_failure")
        consecutive_failures = token.get("consecutive_failures", 0)
        is_still_targeted = token.get("is_still_targeted", True)

        if days_since_last_failure is not None and consecutive_failures >= 5 and is_still_targeted:
            findings.append({
                "severity": "medium",
                "issue": f"Token '{token_id}' has failed {consecutive_failures} consecutive sends but is still targeted.",
            })
    return findings
