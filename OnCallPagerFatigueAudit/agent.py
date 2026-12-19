"""Audit on-call rotations for page-volume-driven alert fatigue risk."""
from typing import Any


def audit(rotations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for rotation in rotations:
        name = rotation.get("name", "<unknown>")
        pages_last_week = rotation.get("pages_last_week", 0)
        actionable_page_ratio = rotation.get("actionable_page_ratio", 1.0)

        if pages_last_week >= 50 and actionable_page_ratio < 0.3:
            findings.append({
                "severity": "high",
                "issue": f"Rotation '{name}' received {pages_last_week} pages last week, only {actionable_page_ratio:.0%} actionable.",
            })
        elif pages_last_week >= 50:
            findings.append({
                "severity": "medium",
                "issue": f"Rotation '{name}' received {pages_last_week} pages last week.",
            })
    return findings
