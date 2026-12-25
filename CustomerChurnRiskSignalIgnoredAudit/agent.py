"""Audit customer health scoring for accounts with strong churn-risk signals that have no active save-play assigned."""
from typing import Any


def audit(accounts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for acct in accounts:
        name = acct.get("name", "<unknown>")
        usage_decline_pct_30d = acct.get("usage_decline_pct_30d", 0)
        has_active_save_play = acct.get("has_active_save_play", False)
        is_high_value = acct.get("is_high_value", False)

        if is_high_value and usage_decline_pct_30d >= 50 and not has_active_save_play:
            findings.append({
                "severity": "high",
                "issue": f"High-value account '{name}' has a {usage_decline_pct_30d}% usage decline with no active save play.",
            })
        elif usage_decline_pct_30d >= 50 and not has_active_save_play:
            findings.append({
                "severity": "medium",
                "issue": f"Account '{name}' has a {usage_decline_pct_30d}% usage decline with no active save play.",
            })
    return findings
