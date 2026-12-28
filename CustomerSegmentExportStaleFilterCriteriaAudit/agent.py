"""Flags recurring segment exports whose filter criteria predate a changed business rule."""

from typing import Any


def audit(segments: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for segment in segments:
        name = segment.get("segment_name", "unknown")
        filter_last_reviewed_days_ago = segment.get("filter_last_reviewed_days_ago", 0)
        underlying_rule_changed_since_review = segment.get("underlying_rule_changed_since_review", False)
        is_actively_used_in_campaigns = segment.get("is_actively_used_in_campaigns", False)
        recipient_count = segment.get("recipient_count", 0)

        if not underlying_rule_changed_since_review:
            continue

        if is_actively_used_in_campaigns and recipient_count > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has filter criteria last reviewed {filter_last_reviewed_days_ago} "
                    "days ago, predating a since-changed business rule, and is actively used "
                    f"in campaigns reaching {recipient_count} recipients."
                ),
            })
        elif is_actively_used_in_campaigns:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has stale filter criteria predating a since-changed business "
                    "rule, and is still used in active campaigns."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has stale filter criteria predating a since-changed business "
                    "rule, though not currently used in a live campaign."
                ),
            })
    return findings
