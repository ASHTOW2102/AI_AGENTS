"""Audit webhook subscriber endpoints for sustained delivery failure without deactivation."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ep in endpoints:
        url = ep.get("url", "<unknown>")
        consecutive_failures = ep.get("consecutive_failures", 0)
        auto_deactivated = ep.get("auto_deactivated", False)
        last_success_days_ago = ep.get("last_success_days_ago", 0)

        if not auto_deactivated and consecutive_failures >= 50:
            findings.append({
                "severity": "high",
                "issue": f"Webhook endpoint '{url}' has {consecutive_failures} consecutive failures and is still active.",
            })
        elif not auto_deactivated and last_success_days_ago >= 14:
            findings.append({
                "severity": "medium",
                "issue": f"Webhook endpoint '{url}' has not received a successful delivery in {last_success_days_ago} days.",
            })
    return findings
