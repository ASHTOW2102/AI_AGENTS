"""Flags scheduled report recipient lists with members no longer on the relevant team after a reorg."""

from typing import Any


def audit(reports: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for report in reports:
        name = report.get("report_name", "unknown")
        stale_recipient_count = report.get("stale_recipient_count_after_reorg", 0)
        report_contains_sensitive_data = report.get("contains_sensitive_data", False)
        days_since_reorg = report.get("days_since_reorg", 0)
        list_last_reviewed_days_ago = report.get("recipient_list_last_reviewed_days_ago", 0)

        if stale_recipient_count == 0:
            continue

        if report_contains_sensitive_data and days_since_reorg > 30:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} still sends to {stale_recipient_count} recipients who left the "
                    f"relevant team {days_since_reorg} days ago, and the report contains "
                    "sensitive data."
                ),
            })
        elif days_since_reorg > 30:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} still sends to {stale_recipient_count} recipients who left the "
                    f"relevant team {days_since_reorg} days ago."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has {stale_recipient_count} recipients who may no longer need it, "
                    f"last reviewed {list_last_reviewed_days_ago} days ago."
                ),
            })
    return findings
