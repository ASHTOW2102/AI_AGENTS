"""Flags email templates whose unsubscribe link fails to resolve for a specific segment."""

from typing import Any


def audit(templates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for template in templates:
        name = template.get("template_name", "unknown")
        unsubscribe_broken_for_segment = template.get("unsubscribe_link_broken_for_segment", "")
        affected_recipient_count = template.get("affected_recipient_count", 0)
        is_regulated_jurisdiction_segment = template.get("is_regulated_jurisdiction_segment", False)

        if not unsubscribe_broken_for_segment:
            continue

        if is_regulated_jurisdiction_segment and affected_recipient_count > 100:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s unsubscribe link is broken for the "
                    f"'{unsubscribe_broken_for_segment}' segment, affecting "
                    f"{affected_recipient_count} recipients in a jurisdiction where opt-out "
                    "compliance is legally required."
                ),
            })
        elif affected_recipient_count > 100:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s unsubscribe link is broken for the "
                    f"'{unsubscribe_broken_for_segment}' segment, affecting "
                    f"{affected_recipient_count} recipients."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s unsubscribe link is broken for the "
                    f"'{unsubscribe_broken_for_segment}' segment."
                ),
            })
    return findings
