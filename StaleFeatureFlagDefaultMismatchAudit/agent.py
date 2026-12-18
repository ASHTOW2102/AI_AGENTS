"""Audit feature flags for fallback defaults that drifted from reality."""
from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("name", "<unknown>")
        fallback_default = flag.get("fallback_default")
        current_served_value = flag.get("current_served_value")
        days_at_current_value = flag.get("days_at_current_value", 0)

        if fallback_default != current_served_value and days_at_current_value >= 60:
            findings.append({
                "severity": "high",
                "issue": f"Flag '{name}' has served '{current_served_value}' for {days_at_current_value} days but its fallback default is '{fallback_default}'.",
            })
        elif fallback_default != current_served_value and days_at_current_value >= 14:
            findings.append({
                "severity": "medium",
                "issue": f"Flag '{name}' fallback default '{fallback_default}' differs from the served value '{current_served_value}'.",
            })
    return findings
