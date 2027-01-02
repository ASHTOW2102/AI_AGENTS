"""Audit customer review moderation queues for stale backlogs that auto-publish."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("backlog_older_than_sla", False)
        flag_b = item.get("reviews_publish_automatically_after_timeout", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Moderation queue '{name}' backlog exceeds SLA and reviews auto-publish after timeout.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Moderation queue '{name}' backlog exceeds SLA.",
            })
    return findings
