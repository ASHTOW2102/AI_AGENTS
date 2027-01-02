"""Audit loyalty point expiry schedules for missing customer notice."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("points_expire_on_fixed_schedule", False)
        flag_b = item.get("no_expiry_notice_sent", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Loyalty program '{name}' expires points on a fixed schedule with no advance notice sent.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Loyalty program '{name}' expires points on a fixed schedule.",
            })
    return findings
