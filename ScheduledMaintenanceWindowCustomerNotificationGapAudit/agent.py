"""Audit scheduled maintenance windows for ones with no customer notification sent ahead of time."""
from typing import Any


def audit(windows: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for w in windows:
        name = w.get("name", "<unknown>")
        causes_downtime = w.get("causes_downtime", False)
        notification_sent_hours_ahead = w.get("notification_sent_hours_ahead", 0)
        required_notice_hours = w.get("required_notice_hours", 24)

        if causes_downtime and notification_sent_hours_ahead == 0:
            findings.append({
                "severity": "high",
                "issue": f"Maintenance window '{name}' causes downtime with no customer notification sent.",
            })
        elif causes_downtime and notification_sent_hours_ahead < required_notice_hours:
            findings.append({
                "severity": "medium",
                "issue": f"Maintenance window '{name}' gave only {notification_sent_hours_ahead}h notice versus a required {required_notice_hours}h.",
            })
    return findings
