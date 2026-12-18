"""Audit notification channels for missing event deduplication."""
from typing import Any


def audit(channels: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for channel in channels:
        name = channel.get("name", "<unknown>")
        has_deduplication = channel.get("has_deduplication", False)
        duplicate_sends_last_day = channel.get("duplicate_sends_last_day", 0)

        if not has_deduplication and duplicate_sends_last_day >= 20:
            findings.append({
                "severity": "high",
                "issue": f"Channel '{name}' sent {duplicate_sends_last_day} duplicate notifications in the last day.",
            })
        elif not has_deduplication and duplicate_sends_last_day >= 5:
            findings.append({
                "severity": "medium",
                "issue": f"Channel '{name}' sent {duplicate_sends_last_day} duplicate notifications in the last day.",
            })
    return findings
