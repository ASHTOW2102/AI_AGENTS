"""Audit backup systems for restore drills that are overdue relative to policy."""
from typing import Any


def audit(systems: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for sys_ in systems:
        name = sys_.get("name", "<unknown>")
        days_since_last_restore_drill = sys_.get("days_since_last_restore_drill", 0)
        max_days_between_drills = sys_.get("max_days_between_drills", 90)
        is_tier1 = sys_.get("is_tier1", False)

        if is_tier1 and days_since_last_restore_drill > max_days_between_drills:
            findings.append({
                "severity": "high",
                "issue": f"Tier-1 system '{name}' has gone {days_since_last_restore_drill}d without a restore drill (policy: {max_days_between_drills}d).",
            })
        elif not is_tier1 and days_since_last_restore_drill > max_days_between_drills:
            findings.append({
                "severity": "medium",
                "issue": f"System '{name}' has gone {days_since_last_restore_drill}d without a restore drill (policy: {max_days_between_drills}d).",
            })
    return findings
